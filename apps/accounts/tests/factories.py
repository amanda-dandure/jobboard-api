import factory
from django.contrib.auth import get_user_model
from apps.jobs.models import Job, Category

User = get_user_model()


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"user_{n}")
    email = factory.LazyAttribute(lambda o: f"{o.username}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    password = factory.PostGenerationMethodCall("set_password", "testpass123")


class EmployerFactory(UserFactory):
    role = User.Role.EMPLOYER
    company_name = factory.Faker("company")


class JobSeekerFactory(UserFactory):
    role = User.Role.JOB_SEEKER


class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Category

    name = factory.Sequence(lambda n: f"Category {n}")
    slug = factory.LazyAttribute(lambda o: o.name.lower().replace(" ", "-"))


class JobFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Job

    employer = factory.SubFactory(EmployerFactory)
    title = factory.Faker("job")
    description = factory.Faker("paragraph", nb_sentences=5)
    requirements = factory.Faker("paragraph", nb_sentences=3)
    category = factory.SubFactory(CategoryFactory)
    location = "Johannesburg"
    job_type = Job.JobType.FULL_TIME
    experience_level = Job.ExperienceLevel.JUNIOR
    salary_min = 25000
    salary_max = 40000
