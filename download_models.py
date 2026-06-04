import urllib.request
import os

os.makedirs("models", exist_ok=True)

files = {
    "opencv_face_detector.pbtxt":
    "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/opencv_face_detector.pbtxt",

    # FIXED LINK
    "opencv_face_detector_uint8.pb":
    "https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20170830/opencv_face_detector_uint8.pb",

    "age_deploy.prototxt":
    "https://raw.githubusercontent.com/spmallick/learnopencv/master/AgeGender/age_deploy.prototxt",

    "gender_deploy.prototxt":
    "https://raw.githubusercontent.com/spmallick/learnopencv/master/AgeGender/gender_deploy.prototxt",

    "age_net.caffemodel":
    "https://github.com/spmallick/learnopencv/raw/master/AgeGender/age_net.caffemodel",

    "gender_net.caffemodel":
    "https://github.com/spmallick/learnopencv/raw/master/AgeGender/gender_net.caffemodel"
}

for filename, url in files.items():
    try:
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(
            url,
            f"models/{filename}"
        )
        print(f"{filename} downloaded!")

    except Exception as e:
        print(f"Error in {filename}")
        print(e)

print("All downloads finished!")