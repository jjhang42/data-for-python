import cv2


def ft_load(path: str) -> list:
    try:
        img = cv2.imread(path)
        print(f"The shape of image is: {img.shape}")
        if img is None:
            raise ValueError("Invalid file extension")
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        return (img)
    except ValueError as v:
        print(v)
        return []
