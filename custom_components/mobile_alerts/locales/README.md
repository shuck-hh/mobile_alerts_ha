# How to translate

1. Update the pot:

```pybabel extract -o locales/messages.pot .```
2. Translate (eg. en)
```pybabel init -i locales/messages.pot -d locales -l en```
3. Compile
```pybabel compile -d locales```
