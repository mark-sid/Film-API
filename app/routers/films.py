from fastapi import APIRouter
from controllers import films

router = APIRouter(tags=["Films"])

router.post("/films", description="Controller to add film")(films.add_film)
router.get("/films", description="Controller to read all films")(films.get_films)
router.get("/films/{film_id}", description="Controller to get film")(films.get_film)
router.put("/films/{film_id}", description="Controller to update film")(films.update_film)
router.delete("/films/{film_id}", description="Controller to delete film")(films.delete_film)
router.get("/best-films/{limit}", description="Controller to get best films by rating")(films.get_best_films)