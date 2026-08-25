# Notes

Django has a root project

```shell
django-admin startproject backend
```

a django project can have many different apps for example auth or api for fetching external data

Example for E-Commerce

- `accounts:` Manages user registration, login, profile custom fields, and shipping addresses.

- `products:` Handles the product catalog, category trees, inventory stock levels, and search features.

- `cart:` Manages the user's active session, adding items, modifying quantities, and applying discount codes.

- `orders:` Handles checkout processing, payment gateway integration, invoice generation, and status tracking.

- `reviews:` Manages customer ratings, text comments, and product Q&A.

```shell
cd backend
```

```shell
python manage.py startapp firstapp
```

```shell
python manage.py makemigrations
```

```shell
python manage.py migrate
```

```shell
python manage.py runserver
```

django uses a MVT model

- Models (Database schemas/How data is strucutred and stored)
- Views (logic/user interactions for the application and can return rendered pages along with passed in data)
- Templates (the actual html page using the django template langauge for styling and look)
