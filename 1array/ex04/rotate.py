from load_image import ft_load, grayscale, zoom
import cv2
import matplotlib.pyplot as plt


def main():
    try:
        img = ft_load("animal.jpeg")
        if img is []:
            raise ValueError("Failed to load image")
        img = zoom(img, 450, 100)
        img = grayscale(img)
        print(f"The shape of image is: {img.shape}")
        print(img)
        img = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
        img = cv2.flip(img, 0)
        plt.imshow(img, cmap="gray")
        print(f"New shape after Transpose: {img.shape}")
        print(img)
        plt.show()
    except ValueError as e:
        print(f"Error: ft_rotate: {e}")


if __name__ == "__main__":
    main()
