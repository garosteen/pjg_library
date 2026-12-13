
"""
What is a labyrinth, and how do you make one?

- A single path
- Starts at the outside
- Ends at the center
- No empty gaps (space-filling)
- Define the shape (regular polygon)

The strategy that came to mind was to define each "ring"/"course" as a collection of vertices
And connect them
Each ring holds the shape of the polygon
Circular labyrinths will just need plenty of vertices?
(Could allow the added vertices at each level to either hold to the polygon or become more circular)

What do I need to consider about the pathfinding?
- Don't leave a ring with only one vertex left
- Don't block off unreachable areas

- Should I have a collection of points to go to?
- How do I know which points they are allowed to connect to?
- Linked list type system?
    - Create a data structure, which has links to the same-ring points and the next ring and previous ring points?

"""
class Labyrinth:
    def __init__(self, num_courses=7, vertices=4, center=(0,0), radius=1.0):
        self.num_courses = num_courses
        self.vertices = vertices
        self.center = center
        self.radius = radius

        # 

"""
Does it need to know what it's connected to, or just which connections are possible?

"""
class LabyrinthPoint:
    def __init__(self, x, y): 
        self.x = x
        self.y = y
        self.prev: LabyrinthPoint = None 
        self.next: LabyrinthPoint = None
        self.candidates = [] # list of LPs

    def add_candidate(self, other):
        # Should I check whether the candidate is already on the list?
        # Should I check whether this LP even has room for candidates (prev/next are none)?
        self.candidates.append(other)
        other.candidates.append(self)

    def connect(self, other):
        # Make self.next the other
        # Make other.prev the self
        self.next = other
        other.prev = self
        if self.prev is not None:
            for c in self.candidates:
                c.candidates.remove(self)
                # Should I try/catch?
                # Should I create an equality method to determine whether an LP is equal?
            # Should I *actually* remove the candidates? Do I need to keep them in case of backtracking? There's not much harm in keeping them, right?
            self.candidates = []
        # Remove potential connections if prev and next are occupied
        # (remove from self, AND remove self from others)
        pass
