import math

class DragonCurve:
    """
    Possible implementation of a dragon curve:
    Give it the two "control points," i.e. the starting points of the line segment
    Give it number of iterations
    Receive a list of points
    Give or set the direction/curvature? 

    Alternative:
    Just give the number of iterations, and its up to me to scale/rotate them as needed?
    Relative to a 1-unit high and 1.5 wide bounding box, the control points are 1 unit apart, 1/3 away from the left, and 2/3 away from the top

    """
    curvature = 1

    def __init__(self, start, end, curvature = -1, ratio = 0.5, height = 0.5):
        self.iterations = {} # Lookup: each iteration has points?
        self.start = start
        self.end = end
        self.curvature = curvature # TODO: boolean?
        self.ratio = ratio
        self.height = height
        
        points = []
        points.append(start)
        points.append(end)
        self.iterations[0] = points
        #self.ratio = 0.6237
        #self.height = 0.4034

    def get(self, iteration):
        # Check if it's in the dictionary
        if iteration in self.iterations:
            print(f"Dragon Curve: found iteration in dictionary {iteration}")
            return self.iterations[iteration]

        for i in range(iteration+1):
            if i in self.iterations:
                continue # I hope this is how continue works
            # Add a point between each set of points, at half distance from center, to the left or right, alternating
            print(f"Calculating iteration {i}")
            prior_iteration = self.iterations[i-1]
            new_points = []
            previous = None
            direction = self.curvature
            new_points.append(prior_iteration[0])
            for p in prior_iteration:
                if previous:
                    # Find center:
                    diffx = p[0] - previous[0]
                    diffy = p[1] - previous[1]
                    dist = math.sqrt(diffx*diffx + diffy*diffy)
                    ratio = self.ratio
                    if direction == -1:
                        ratio = 1-ratio
                    branch_point = (previous[0] + diffx*ratio, previous[1] + diffy*ratio)
                    angle = math.atan2(diffy, diffx)
                    # Now, from the center, to the radius, at angle + direction * PI/2

                    shift_angle = angle + direction * math.pi/2.0
                    h = self.height * dist

                    new_x = math.cos(shift_angle)*h + branch_point[0]
                    new_y = math.sin(shift_angle)*h + branch_point[1]
                    new_point = (new_x, new_y)
                    new_points.append(new_point)
                    new_points.append(p)
                    direction = direction * -1

                previous = p
            self.iterations[i] = new_points
        return self.iterations[iteration]
