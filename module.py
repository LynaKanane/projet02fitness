from abc import ABC, abstractmethod

# ====================================
# 1️⃣ Classe abstraite : AcademicElement
# ====================================
class AcademicElement(ABC):
    """Abstract base class for academic entities (Module, Unit, Semester, etc.)."""

    def __init__(self, name, title, coef=0, credit=0):
        self.name = name
        self.title = title
        self.coef = coef
        self.credit = credit
        self._WEEKS = 15  # Encapsulation: private attribute

    @abstractmethod
    def calculate_average(self):
        """Abstract method to be implemented by subclasses."""
        pass

    @abstractmethod
    def calculate_credits(self):
        """Abstract method to be implemented by subclasses."""
        pass


# ====================================
# 2️⃣ Classe Module
# ====================================
class Module(AcademicElement):
    """Represents a teaching module with pedagogical and evaluation attributes."""

    def __init__(
        self,
        name: str = "",
        title: str = "",
        coef: int = 1,
        credit: int = 1,
        hours_lecture: float = 1.5,
        hours_td: float = 0,
        hours_tp: float = 0,
        teaching_mode: str = "In-person",
        continous_percent: int = 40,
        exam_percent: int = 60
    ):
        super().__init__(name, title, coef, credit)
        self.hours_lecture = hours_lecture
        self.hours_td = hours_td
        self.hours_tp = hours_tp
        self.teaching_mode = teaching_mode
        self.evaluation_continous_percent = continous_percent
        self.evaluation_exam_percent = exam_percent

        # Encapsulation: private attribute for grades
        self._grades = {"tp": 0, "td": 0, "exam": 0}
        self.total_hours = self._WEEKS * (self.hours_lecture + self.hours_td + self.hours_tp)

    def set_grade(self, tp=None, td=None, exam=None):
        if tp is not None:
            self._grades["tp"] = tp
        if td is not None:
            self._grades["td"] = td
        if exam is not None:
            self._grades["exam"] = exam

    def calculate_average(self):
        """Calculate the module's average using encapsulated grades."""
        tp = self._grades["tp"]
        td = self._grades["td"]
        exam = self._grades["exam"]

        percent_exam = self.evaluation_exam_percent
        percent_tp = percent_td = 0

        if self.hours_tp and self.hours_td:
            percent_tp = percent_td = self.evaluation_continous_percent / 2
        elif self.hours_td:
            percent_td = self.evaluation_continous_percent
        elif self.hours_tp:
            percent_tp = self.evaluation_continous_percent

        return (
            tp * percent_tp / 100 +
            td * percent_td / 100 +
            exam * percent_exam / 100
        )

    def calculate_credits(self):
        """Return the number of credits earned based on the average."""
        avg = self.calculate_average()
        return self.credit if avg >= 10 else 0

    def summary(self):
        return (
            f"Module: {self.title} ({self.name})\n"
            f"Coefficient: {self.coef}, Credits: {self.credit}\n"
            f"Hours: {self.total_hours}h total "
            f"({self.hours_lecture} Lecture, {self.hours_td} TD, {self.hours_tp} TP)\n"
            f"Mode: {self.teaching_mode}, "
            f"Eval: Continous {self.evaluation_continous_percent}% | Exam {self.evaluation_exam_percent}%"
        )


# ====================================
# 3️⃣ Classe Unit
# ====================================
class Unit(AcademicElement):
    """Represents a teaching unit containing multiple modules."""

    def __init__(self, name, title, modules=None, coef=1):
        super().__init__(name, title, coef)
        self._modules = modules or []

    def add_module(self, module):
        self._modules.append(module)

    def calculate_average(self):
        if not self._modules:
            return 0
        total = sum(m.calculate_average() * m.coef for m in self._modules)
        total_coef = sum(m.coef for m in self._modules)
        if total_coef == 0:
            return 0
        return total / total_coef

    def calculate_credits(self):
        return sum(m.calculate_credits() for m in self._modules)


# ====================================
# 4️⃣ Classe Semester
# ====================================
class Semester(AcademicElement):
    """Represents an academic semester containing multiple units (UEs)."""

    def __init__(self, name, title, units=None, coef=1):
        super().__init__(name, title, coef)
        self._units = units or []

    def add_unit(self, unit):
        self._units.append(unit)

    def calculate_average(self):
        if not self._units:
            return 0
        total = sum(u.calculate_average() * u.coef for u in self._units)
        total_coef = sum(u.coef for u in self._units)
        if total_coef == 0:
            return 0
        return total / total_coef

    def calculate_credits(self):
        return sum(u.calculate_credits() for u in self._units)

    def summary(self):
        return f"Semester: {self.title} ({self.name}) with {len(self._units)} units"


# ====================================
# 5️⃣ Partie test (main)
# ====================================
if __name__ == "__main__":
    # --- Création des modules ---
    m1 = Module("MTI", "Methods & Technologies of Implementation", coef=3, credit=5, hours_tp=1.5)
    m1.set_grade(tp=10, exam=12)

    m2 = Module("AABD", "Database Architecture and Administration", coef=2, credit=4, hours_tp=1.5)
    m2.set_grade(tp=8, exam=6)

    # --- Création d'une unité ---
    u1 = Unit("UEM11", "UE Méthodologie", [m1, m2], coef=3)

    # --- Création d'un semestre ---
    s1 = Semester("S1", "Semestre 1", [u1], coef=1)

    # --- Affichage ---
    print(m1.summary())
    print("\nModule 1 average:", round(m1.calculate_average(), 2))
    print("Module 2 average:", round(m2.calculate_average(), 2))
    print("\nUnit average:", round(u1.calculate_average(), 2))
    print("Unit credits:", u1.calculate_credits())
    print("\nSemester average:", round(s1.calculate_average(), 2))
    print("Semester credits:", s1.calculate_credits())
