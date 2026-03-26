from load_image import ft_load
import cv2
import matplotlib.pyplot as plt


def zoom(img: list, x: int, y: int) -> list:
    zoomed_img = img[y:y+400, x:x+400]
    return zoomed_img


def grayscale(img: list) -> list:
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return (gray_img)


def main():
    try:
        img = ft_load("animal.jpeg")
        if img is None:
            raise ValueError("Could not load image")
        print(img)
        zoomed_img = zoom(img, 400, 100)
        zoomed_img = grayscale(zoomed_img)
        plt.imshow(zoomed_img, cmap='gray')
        print(f"New shape after slicing: {zoomed_img.shape}")
        print(zoomed_img)
        plt.show()
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
