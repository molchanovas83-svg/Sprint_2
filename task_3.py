class PointsForPlace():  
    @staticmethod
    def get_points_for_place(place):
        points = 0
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
            return None
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
            return None
        elif 1 <= place <= 100:
            points = 101 - place
            return points
        

class PointsForMeters():
    @staticmethod
    def get_points_for_meters(meters):
        points = 0
        if meters < 0:
            print('Количество метров не может быть отрицательным')
            return None
        else:
            points = meters * 0.5
            return points

class TotalPoints(PointsForPlace, PointsForMeters):
    def get_total_points(self, meters, place):
        result1 = self.get_points_for_place(place)
        result2 = self.get_points_for_meters(meters)
        if result1 is None or result2 is None:
            return 'Некорректные данные'   
        return result1 + result2
    
points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(0, 0)) 