def get_recommendation(face_shape):
    recommendations = {
        "Oval": {
            "hairstyle": {
                "name": "Side Part",
                "image": "side_part.jpg.jpg"
            },
            "beard": {
                "name": "Light Stubble",
                "image": "light_stubble.jpg.jpg"
            }
        },

        "Round": {
            "hairstyle": {
                "name": "Pompadour",
                "image": "pompadour.jpg.jpg"
            },
            "beard": {
                "name": "Full Beard",
                "image": "full_beard.jpg.jpg"
            }
        },

        "Square": {
            "hairstyle": {
                "name": "French Crop",
                "image": "french_crop.jpg.jpg"
            },
            "beard": {
                "name": "Goatee",
                "image": "goatee.jpg.jpg"
            }
        },

        "Heart": {
            "hairstyle": {
                "name": "Fringe",
                "image": "fringe.jpg.jpg"
            },
            "beard": {
                "name": "Heavy Stubble",
                "image": "heavy_stubble.jpg.jpg"
            }
        },

        "Diamond": {
            "hairstyle": {
                "name": "Textured Quiff",
                "image": "textured_quiff.jpg.jpg"
            },
            "beard": {
                "name": "Short Boxed Beard",
                "image": "short_boxed.jpg.jpg"
            }
        },

        "Oblong": {
            "hairstyle": {
                "name": "Crew Cut",
                "image": "crew_cut.jpg.jpg"
            },
            "beard": {
                "name": "Clean Shave",
                "image": "clean_shave.jpg.jpg"
            }
        }
    }

    return recommendations.get(
        face_shape,
        {
            "hairstyle": {
                "name": "Buzz Cut",
                "image": "buzz_cut.jpg.jpg"
            },
            "beard": {
                "name": "Light Stubble",
                "image": "light_stubble.jpg.jpg"
            }
        }
    )