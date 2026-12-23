import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import sounddevice as sd
import soundfile as sf
import random
import time
import os

# 1. 自分の声をマイクで録音してWAVファイルで作成する
def record_wav(filepath: str, prompt: str, duration: float = 2.5, samplerate: int = 44100) -> None:
    if os.path.exists(filepath):
        return  # すでに録音済みならスキップ
    
    input(f"\n準備ができたら Enter を押して「{prompt}」と話してください（{duration}秒間録音）...")
    print("● 録音中...")
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="float32")
    sd.wait()
    sf.write(filepath, recording, samplerate)
    print(f"保存しました: {filepath}")

def prepare_my_voices() -> dict[str, str]:
    files = {
        "janken": "audio/janken.wav",
        "aiko": "audio/aiko.wav",
        "win": "audio/win.wav",
        "lose": "audio/lose.wav",
    }
    }
    print("=== 最初に自分の声を録音します（1回だけ） ===")
    record_wav(files["janken"], "じゃんけん、ぽん！", duration=2.5)
    record_wav(files["aiko"], "あいこでしょ！", duration=2.5)
    record_wav(files["win"], "あなたの勝ち！", duration=2.5)
    record_wav(files["lose"], "あなたの負け！", duration=2.5)
    return files

# 2. 作成したWAVファイルを再生する
def play_wav(filepath: str) -> None:
    data, samplerate = sf.read(filepath)
    sd.play(data, samplerate)
    sd.wait()

# 3. 指の関節の座標からグー・チョキ・パーを判定
def detect_hand(landmarks) -> str:
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    fingers_up = [landmarks[tip].y < landmarks[pip].y for tip, pip in zip(tips, pips)]
    up_count = sum(fingers_up)

    if up_count == 0:
        return "グー"
    elif up_count == 2 and fingers_up[0] and fingers_up[1]:
        return "チョキ"
    elif up_count >= 4:
        return "パー"
    else:
        return "不明"

# 4. カメラ映像を画面に表示しながらユーザーの手を認識する
def get_user_gesture(cap, detector) -> str:
    print("カメラに手をかざしてください...（ウィンドウが出ます）")
    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # 鏡のように左右反転して見やすくする
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        result = detector.detect(mp_image)

        detected = "不明"
        if result.hand_landmarks:
            detected = detect_hand(result.hand_landmarks[0])

        # カメラ画面上に案内文字を表示
        cv2.putText(frame, "Show Rock, Scissors, or Paper!", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        cv2.imshow("Janken Camera", frame)

        # キー入力待ち（ウィンドウ更新に必要）
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        if detected != "不明":
            # 認識した手が一瞬見えるように少しだけ待つ
            time.sleep(0.5)
            return detected

    return "不明"

# 5. 勝敗を判定
def judge(user: str, pc: str) -> str:
    if user == pc:
        return "あいこ"
    elif (user == "グー" and pc == "チョキ") or \
         (user == "チョキ" and pc == "パー") or \
         (user == "パー" and pc == "グー"):
        return "勝ち"
    else:
        return "負け"

# おもしろい工夫：手を絵文字で表示
def print_hand_art(name: str, hand: str) -> None:
    arts = {
        "グー": "✊ グー",
        "チョキ": "✌️ チョキ",
        "パー": "🖐 パー",
    }
    print(f"{name}: {arts.get(hand, hand)}")

def main() -> None:
    # 自分の声を録音（すでにWAVファイルがある場合はスキップ）
    wav_files = prepare_my_voices()

    base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=1,
        min_hand_detection_confidence=0.6
    )
    detector = vision.HandLandmarker.create_from_options(options)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("カメラが開けませんでした。権限を確認してください。")
        detector.close()
        return

    hands_list = ["グー", "チョキ", "パー"]
    aiko_count = 0

    try:
        while True:
            if aiko_count == 0:
                print("\n--- じゃんけんスタート！ ---")
                play_wav(wav_files["janken"])
            else:
                print(f"\n--- あいこ {aiko_count}回目！ ---")
                play_wav(wav_files["aiko"])

            # カウントダウン（おもしろい工夫）
            for i in [3, 2, 1]:
                print(f"{i}...")
                time.sleep(0.4)

            user_hand = get_user_gesture(cap, detector)
            if user_hand == "不明":
                print("終了しました。")
                break

            pc_hand = random.choice(hands_list)

            print_hand_art("あなた", user_hand)
            print_hand_art("PC    ", pc_hand)

            result = judge(user_hand, pc_hand)

            if result == "あいこ":
                print("あいこ！もう一回！")
                aiko_count += 1
                time.sleep(0.5)
            elif result == "勝ち":
                print("🎉 あなたの勝ち！")
                play_wav(wav_files["win"])
                break
            else:
                print("😢 あなたの負け！")
                play_wav(wav_files["lose"])
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        detector.close()

if __name__ == "__main__":
    main()