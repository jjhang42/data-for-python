import cv2


def zoom(img: list, x: int, y: int) -> list:
    zoomed_img = img[y:y+400, x:x+400]
    return zoomed_img


def grayscale(img: list) -> list:
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return (gray_img)


def ft_load(path: str) -> list:
    try:
        img = cv2.imread(path)
        if img is None:
            raise ValueError("ft_load: Could not load image")
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        return (img)
    except ValueError as v:
        print(v)
        return []
