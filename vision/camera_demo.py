"""
摄像头采集 Demo
- 打开默认摄像头
- 实时显示画面
- 在左上角显示 FPS
- 按 q 退出
"""

import cv2
import time


def main():
    # 打开默认摄像头
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("错误：无法打开摄像头")
        return

    # 设置摄像头分辨率（可选）
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    print("摄像头已打开，按 'q' 退出")

    # FPS 计算变量
    prev_time = time.time()
    fps = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            print("错误：无法读取帧")
            break

        # 计算 FPS
        curr_time = time.time()
        time_diff = curr_time - prev_time

        if time_diff > 0:
            fps = 1 / time_diff

        prev_time = curr_time

        # 在左上角绘制 FPS
        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # 显示画面
        cv2.imshow("Camera Demo", frame)

        # 按 q 退出
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("退出摄像头")
            break

    # 释放资源
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
