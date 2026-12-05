# How to translate

_You may want to use Poedit._

1. Update the pot:
```pybabel extract -o locales/messages.pot .```

2. Translate new (eg. en)
```pybabel init -i locales/messages.pot -d locales -l en```

    Or update exsisting
    ```pybabel update -i locales/messages.pot -d locales -l en```

3. Compile
```pybabel compile -d locales```
