from datetime import datetime


from pydantic import BaseModel, ConfigDict, Field, EmailStr


class UserBase(BaseModel):
   username: str = Field(min_length=1, max_length=50)
   email: EmailStr = Field(min_length=20)


class UserCreate(UserBase):
   pass



class UserResponse(UserBase):
   model_config = ConfigDict(from_attributes=True)


   id:int
   image_file: str | None
   image_path: str



class UserUpdate(BaseModel):
   username: str | None = Field(default=None, min_length=1, max_length=50)
   email: EmailStr | None = Field(deafault=None, min_length=20)
   image_file: str | None = Field(default=None, min_length=1, max_length=200)






class PostBase(BaseModel):
  title: str = Field(min_length=1, max_length=100)
  content: str = Field(min_length=1)
  




class PostCreate(PostBase):
   user_id: int #temporarry

class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    content: str | None = Field(default=None,min_length=1)


class PostResponse(PostBase):
  model_config = ConfigDict(from_attributes=True)


  id: int
  user_id: int

  date_posted: datetime
  author: UserResponse











































 # We are creating a Pydantic class called PostBase that acts like a blueprint for a post.
# It tells our program what information a valid post should contain: a title, some content,
# and an author. Pydantic will automatically check the data for us. The title and author
# must be text with 1 to 100 characters, while the content must be text and cannot be empty.