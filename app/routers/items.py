from fastapi import APIRouter, HTTPException
from typing import Annotated, List
from fastapi import File
import cv2
import numpy as np

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_100)
parameters = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

router = APIRouter()

@router.post("/positions")
async def get_position(file: Annotated[bytes, File()]):
    nparr = np.frombuffer(file, np.uint8)
    img_np = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    img_np = cv2.resize(img_np, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)

    corners, ids, _ = detector.detectMarkers(gray)

    scaled_corners = tuple()

    if len(corners) > 0:
        scaled_corners = ((corner / [img_np.shape[1], img_np.shape[0]]).tolist() for corner in corners[0])

    return {
        "corners": scaled_corners,
        "ids": ids.tolist() if ids is not None else None
    }