# import cloudinary

# cloudinary.config(
#     cloud_name="dsk8ky8ph",
#     api_key="943637615393448",
#     api_secret="BBSq8-gZlXT-Dp43bhYYHk7YfSU"
# )

import os
import cloudinary
from dotenv import load_dotenv

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv(
        "dsk8ky8ph"
    ),
    api_key=os.getenv(
        "943637615393448"
    ),
    api_secret=os.getenv(
        "BBSq8-gZlXT-Dp43bhYYHk7YfSU"
    )
)