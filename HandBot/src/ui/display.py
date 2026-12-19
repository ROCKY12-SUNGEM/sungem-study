import cv2

CONNECTIONS = [(0,1),(1,2),(2,3),(3,4),
               (0,5),(5,6),(6,7),(7,8),
               (5,9),(9,10),(10,11),(11,12),
               (9,13),(13,14),(14,15),(15,16),
               (13,17),(0,17),(17,18),(18,19),(19,20)]


def show(frame, hand, raw, stable, fps):
    h, w = frame.shape[:2]
    if hand:
        points = [(int(x*w), int(y*h)) for x, y, _ in hand.image_points]
        for a, b in CONNECTIONS:
            cv2.line(frame, points[a], points[b], (60, 220, 120), 2)
        for i, point in enumerate(points):
            cv2.circle(frame, point, 4, (0, 220, 255), -1)
            cv2.putText(frame, str(i), point, cv2.FONT_HERSHEY_SIMPLEX,
                        0.35, (255,255,255), 1)
    label = f"{hand.model_label} ({hand.model_score:.2f})" if hand else "NO_HAND"
    for i, label in enumerate((f"Model: {label}",
                               f"Raw: {raw.value} | Control: {stable.value}",
                               f"FPS: {fps:.1f} | Q/ESC: quit")):
        cv2.putText(frame, label, (12, 25+i*26), cv2.FONT_HERSHEY_SIMPLEX,
                    0.57, (0,255,255), 2)
    cv2.imshow("HandBot", frame)
    return cv2.waitKey(1) & 0xFF
