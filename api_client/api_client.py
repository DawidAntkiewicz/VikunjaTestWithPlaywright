from playwright.sync_api import Playwright, Page, expect
import pytest

class ApiClient:
    def __init__(self, playwright: Playwright):
        self.ctx = playwright.request.new_context(base_url="http://localhost:3456/")

    def register(self,email,password,username):
        return self.ctx.post("/register", data={"email":email, "language":"english", "password":password, "username":username})

    def login(self,password, username):
        return self.ctx.post("/login", data={"long_token":True, "password":password, "username":username})
    
    def new_project(self,id,title):
        return self.ctx.put("/project", data={"id":id, "title": title})

    def new_task(self,id,title):
        return self.ctx.put(f"/projects/{id}/tasks", data={"title":title})

    def delete_project(self,id):
        return self.ctx.delete(f"/projects/{id}/tasks")

    def delete_task(self, id):
        return self.ctx.delete(f"tasks/{id}")



def test_login(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.login("hardcore11","dominik21")
    expect(response).to_be_ok()
    assert response.status == 200

def test_register_and_new_project(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.register("dominik@gg.com","hardcore11","dominik21")
    expect(response).to_be_ok()
    assert response.status == 200

def test_new_project(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.new_project("5", "projekt testowy")
    expect(response).to_be_ok()
    assert response.status == 200

def test_new_task(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.new_task("5", "task testowy")
    expect(response).to_be_ok()
    assert response.status == 200

def test_task_deletion(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.delete_task("5")
    expect(response).to_be_ok()
    assert response.status == 200

def test_delete_project(playwright: Playwright):
    request = ApiClient(playwright)
    response = request.delete_project("5")
    expect(response).to_be_ok()
    assert response.status == 200