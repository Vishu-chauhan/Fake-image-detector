from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import io
from PIL import Image, ImageChops, ImageEnhance
import traceback

app = FastAPI()

# ✅ Allow frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all frontend requests
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Function to detect if an image is edited
def detect_edited_image(image: Image.Image) -> str:
    try:
        original = image.convert("RGB")
        temp_image = "temp.jpg"
        original.save(temp_image, "JPEG", quality=90)

        compressed = Image.open(temp_image)
        diff = ImageChops.difference(original, compressed)

        enhancer = ImageEnhance.Contrast(diff)
        diff = enhancer.enhance(10)

        diff_gray = diff.convert("L")
        mean_diff = np.mean(np.array(diff_gray))

        return "Edited/Manipulated" if mean_diff > 5 else "Original"

    except Exception as e:
        print("❌ ELA Error:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Image processing failed")

# ✅ API to analyze image
@app.post("/analyze/")
async def analyze_image(image: UploadFile = File(...)):
    try:
        if not image:
            raise HTTPException(status_code=400, detail="No image uploaded")

        contents = await image.read()
        img = Image.open(io.BytesIO(contents))

        if img.format not in ["JPEG", "PNG"]:
            raise HTTPException(status_code=400, detail="Invalid image format. Only JPEG and PNG allowed.")

        result = detect_edited_image(img)

        return {"status": result}

    except Exception as e:
        print("❌ Backend Error:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Failed to analyze image")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)  # Change port to 8081
