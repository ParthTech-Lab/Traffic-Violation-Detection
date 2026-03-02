from sklearn.linear_model import LogisticRegression

speed = [[30], [40], [50], [70], [90]]
violation = [0, 0, 0, 1, 1]

model = LogisticRegression()
model.fit(speed, violation)

test_speed = [[75]]
prediction = model.predict(test_speed)

print("Speed:", test_speed[0][0], "Violation:", prediction[0])