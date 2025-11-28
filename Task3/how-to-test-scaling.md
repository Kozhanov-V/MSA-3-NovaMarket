# Как проверить динамическое масштабирование scaletestapp

## 1. Подготовка кластера (minikube)

1. Убедитесь, что установлены:
    - `minikube`
    - `kubectl`
    - `python3` и `pip` (для Locust)
2. Запустите minikube (пример):
   ```bash
   minikube start --cpus=4 --memory=4096
