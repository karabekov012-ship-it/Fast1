from fastapi import FastAPI
from my_site.api import user, auth, category, subcategory, product, productimage, review
from my_site.admin.setup import setup_admin
import uvicorn

my_site = FastAPI(title='Shop Site')
setup_admin(my_site)
my_site.include_router(user.user_router)
my_site.include_router(category.category_router)
my_site.include_router(subcategory.subcategory_router)
my_site.include_router(product.product_router)
my_site.include_router(productimage.product_image_router)
my_site.include_router(review.review_router)
my_site.include_router(auth.auth_router)

if __name__ == '__main__':
    uvicorn.run(my_site, host='127.0.0.1', port=8000)