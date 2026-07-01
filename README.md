# situ-devops-08 Лаб 8. Kubernetes - kustomize

Проект состоит из Flask и Redis. Flask обрабатывает HTTP-запросы и увеличивает счетчик посещений, который хранится в Redis. 
Оба компонента развернуты в Kubernetes с помощью Deployment. 
Для сетевого взаимодействия используются Service: Flask обращается к Redis по DNS-имени `redis`, а пользователи — к сервису Flask, который распределяет запросы между несколькими репликами приложения. 
Для разных окружений используется Kustomize с отдельными overlay для dev и prod.
В dev разворачиваются 2 реплики Flask, в prod — 5 реплик.

## Запуск и деплой
```
eval $(minikube docker-env)
eval $(minikube docker-env)
docker build -t flask-counter:latest .
kubectl apply -k overlays/prod 
```

## Проверка работы
```
kubectl get deployments -n flask-app              
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
flask   5/5     3            5           13d
redis   1/1     1            1           13d
```
Открываем доступ к приложению
```
minikube service flask -n flask-app --url                                        
http://127.0.0.1:54541
```
Проверяем балансировку
```
for i in {1..10}; do curl -s http://localhost:54541; echo; done
Visits: 153533
Pod: flask-54b6b68d77-vwhds
Visits: 153534
Pod: flask-54b6b68d77-7zd2b
Visits: 153535
Pod: flask-54b6b68d77-ctwjk
Visits: 153536
Pod: flask-54b6b68d77-7zd2b
Visits: 153537
Pod: flask-54b6b68d77-7zd2b
Visits: 153538
Pod: flask-54b6b68d77-xsxrq
Visits: 153539
Pod: flask-54b6b68d77-xsxrq
Visits: 153540
Pod: flask-54b6b68d77-ctwjk
Visits: 153541
Pod: flask-54b6b68d77-7zd2b
Visits: 153542
Pod: flask-54b6b68d77-ctwjk
```
