#from fastapi import FastAPI,HTTPException
#from pydantic import BaseModel
#from products import Products,db



#app=FastAPI()

#@app.get("/product_list/",response_model=list[Products])
#def show_products():
#    print("Check Products")
#    return db

#@app.post("/add_products/",response_model=list[Products])
#def add_products(new_pr:Products):
 #   for Products in db:
  #    if new_pr.pr_name ==Products.pr_name:
   #    raise HTTPException(
    #     status_code=404,
     #    detail="product already exists"
      #)
      #db.append(new_pr)
      #return db

# @app.get("/find_product/",response_model=list[Products])    
# def find_product(id=int):
#     id=int(input("Enter the product id"))
#     for _ in db:
#      if id==products.id:
#         return db

# @app.put("/update_products/",response_model=products)    
# def update_products(id=int):
#     for _ in products:
#      if id==products.id:
#         db.append(products)
#         return list    

# @app.delete("delete_product/",response_model=products)
# def delete_product(id=int):
#     id=int(input("Enter the product id"))
#     for _ in list:
#      if id==products.id:
#         list.pop(index)
#         return list         

from fastapi import FastAPI, HTTPException, status

from products import Product, db


app = FastAPI()

@app.get("/product_list/", response_model=list[Product])
def show_products():
    return db

@app.post("/add_products/", response_model=list[Product])
def add_products(new_pr: Product):

    for product in db:

        if product.id == new_pr.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product already exists"
            )

    db.append(new_pr)

    return db


@app.get("/find_product/{id}", response_model=Product)
def find_product(id: int):

    for product in db:

        if product.id == id:
            return product

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )



@app.put("/update_product/{id}", response_model=Product)
def update_product(id: int, updated_product: Product):

    for index, product in enumerate(db):

        if product.id == id:
            db[index] = updated_product
            return updated_product

        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )



@app.delete("/delete_product/{id}")
def delete_product(id: int):

    for index, product in enumerate(db):

        if product.id == id:

            deleted_product = db.pop(index)

            return {
                "message": "Product deleted successfully",
                "deleted_product": deleted_product
            }

        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )