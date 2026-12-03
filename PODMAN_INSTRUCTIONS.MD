NOTE: If you have Docker instead, you can simply replace 'podman' with 'docker' in these instructions and be sure to have right root permissions.

To run the Conquest_LCG site locally in a rootless podman container;

Open up a command terminal. In it:

Git clone the repo and cd into it. To do this you can run

~~~
git clone https://github.com/C-C-Coalback/Conquest-LCG-Site ConquestSite
cd ConquestSite
~~~

First we setup a podman container to handle Redis cache:
~~~
podman run --rm -it --network=host -p 6379:6379/tcp docker.io/redis:latest
~~~

Now, from inside our `ConquestSite` directory, we create new temporary container;
~~~
podman run --rm -it --network=host -v ${PWD}:/app -w /app -p 8000:8000 docker.io/python:3.13-alpine sh
~~~

# From within the new container, we run;

```
pip install --upgrade pip
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python all_tests.py
```


# Now, you can start the site, if you like, with
`daphne -b 0.0.0.0 -p 8000 conquest_site.asgi:application`

### Or, just exit the container.
`exit`

# To start the site again in a single command, you can use:

Redis-cache:
`podman run --rm -it --network=host -p 6379:6379/tcp docker.io/redis:latest`

Conquest:
```
podman run --rm -it --network=host -v ${PWD}:/app -w /app -p 8000:8000 docker.io/python:3.13-alpine sh -c \
"source .venv/bin/activate && \
daphne -b 0.0.0.0 -p 8000 conquest_site.asgi:application"
```
