from fastapi import FastAPI,Depends,HTTPException,Query
from database import engine,SessionLocal
import  models,schemas
from sqlalchemy.orm import Session
from auth import create_token,verify_token

models.Base.metadata.create_all(bind=engine)
app=FastAPI(telemetry={"logs":False})




#DB dependency
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
            db.close()


# login api
@app.post("/login")
def login():
      return {
            "access_token":create_token({"user":"admin"}),
            "token_type":"bearer"

      }

@app.get("/")
def home():
    return {
        "msg":"first project"
    }





# create blog

@app.post("/blog",response_model=schemas.BlogResponse)
def create_blog(blog:schemas.BlogCreate,db:Session=Depends(get_db),user=Depends(verify_token)):
     new_blog=models.Blog(
          title=blog.title,
          content=blog.content
     )
     db.add(new_blog)
     db.commit()
     db.refresh(new_blog)
     return new_blog



# read all blog
@app.get("/blogs")
def get_blogs(page:int=1,limit:int=5,search:str=Query(default=""),db:Session=Depends(get_db)):
     query=db.query(models.Blog)
     if search:
           query=query.filter(models.Blog.title.ilike(f"%{search}%"))
     total=query.count()
     start=(page-1)*limit
     blogs=query.offset(start).limit(limit).all()
     return {
           "page":page,
           "limit":limit,
           "total":total,
           "data":blogs
     }

# read one blog
@app.get("/blogs/{id}",response_model=schemas.BlogResponse)
def get_blog(id:int,db:Session=Depends(get_db)):
     blog=db.query(models.Blog).filter(models.Blog.id==id).first()
     if not blog:
          raise HTTPException(status_code=404,detail="blog not found")
     return blog



# update blog api
@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def blog_update(id:int,blog:schemas.BlogCreate,db:Session=Depends(get_db),user=Depends(verify_token)):
     existing_blog=db.query(models.Blog).filter(models.Blog.id==id).first()
     if not existing_blog:
               raise HTTPException(status_code=404,detail="blog not found")
     existing_blog.title=blog.title
     existing_blog.content=blog.content
     db.commit()
     return existing_blog



# delete blog api
@app.delete("/blogs/{id}")
def delete_blog(id:int,db:Session=Depends(get_db),user=Depends(verify_token)):
      blog=db.query(models.Blog).filter(models.Blog.id==id).first()
      if not blog:
            raise HTTPException(status_code=404,detail="blog not found")
      db.delete(blog)
      db.commit()
      return{
            "msg":"blog deleted successfully"
      }