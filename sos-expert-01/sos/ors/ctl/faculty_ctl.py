from django.shortcuts import render
from .base_ctl import BaseCtl
from ..service.college_service import CollegeService
from ..service.course_service import CourseService
from ..service.faculty_service import FacultyService
from ..service.subject_service import SubjectService
from ..utility.data_validator import DataValidator
from ..models import Faculty
from ..utility.html_utility import HtmlUtility


class FacultyCtl(BaseCtl):
    def preload(self, request):
        gender_list = ["Male", "Female"]
        college_list = CollegeService().search({})
        subject_list = SubjectService().search({})
        course_list = CourseService().search({})

        preload_data = {}

        preload_data["gender_select"] = HtmlUtility.get_list_from_list("gender", self.form.get("gender"), gender_list)

        preload_data["college_select"] = HtmlUtility.get_list_from_beans("collegeId",int(self.form.get("college_id") or 0),college_list)

        preload_data["subject_select"] = HtmlUtility.get_list_from_beans("subjectId",int(self.form.get("subject_id") or 0),subject_list)

        preload_data["course_select"] = HtmlUtility.get_list_from_beans("courseId",int(self.form.get("course_id") or 0),course_list)

        return preload_data

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('firstName', '')):
            input_error['first_name'] = ' First Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('lastName', '')):
            input_error['last_name'] = 'Last Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('password', '')):
            input_error['password'] = 'password is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('address', '')):
            input_error['address'] = 'address is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('dob', '')):
            input_error['dob'] = 'DOB is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('collegeId', '')):
            input_error['college_id'] = 'College Id is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('collegeName', '')):
            input_error['college_name'] = 'College Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('subjectId', '')):
            input_error['subject_id'] = 'Subject Id is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('subjectName', '')):
            input_error['subject_name'] = 'subject name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('courseId', '')):
            input_error['course_id'] = 'course id  is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('courseName', '')):
            input_error['course_name'] = 'course name is required'
            input_error['error'] = True

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['first_name'] = request.POST.get('firstName')
        self.form['last_name'] = request.POST.get('lastName')
        self.form['email'] = request.POST.get('email')
        self.form['password'] = request.POST.get('password')
        self.form['address'] = request.POST.get('address')
        self.form['gender'] = request.POST.get('gender')
        self.form['dob'] = request.POST.get('dob')
        self.form['college_id'] = request.POST.get('collegeId')
        self.form['subject_id'] = request.POST.get('subjectId')
        self.form['course_id'] = request.POST.get('courseId')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.first_name = self.form['first_name']
        obj.last_name = self.form['last_name']
        obj.email = self.form['email']
        obj.password = self.form['password']
        obj.address = self.form['address']
        obj.gender = self.form['gender']
        obj.dob = self.form['dob']
        obj.college_id = self.form['college_id']
        obj.college_name = CollegeService().get(self.form['college_id']).name
        obj.subject_id = self.form['subject_id']
        obj.subject_name = SubjectService().get(self.form['subject_id']).name
        obj.course_id = self.form['course_id']
        obj.course_name = CourseService().get(self.form['course_id']).name

        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['first_name'] = obj.first_name
        self.form['last_name'] = obj.lastName
        self.form['email'] = obj.email
        self.form['password'] = obj.password
        self.form['address'] = obj.address
        self.form['gender'] = obj.gender
        self.form['dob'] = obj.dob.strftime('%Y-%m-%d')
        self.form['college_id'] = obj.college_id
        self.form['college_name'] = obj.college_name
        self.form['subject_id'] = obj.subject_id
        self.form['subject_name'] = obj.subject_name
        self.form['course_id'] = obj.course_id
        self.form['course_name'] = obj.course_name

    def display(self, request, id=0):

        if id > 0:
            user = self.get_service().get(id)
            self.model_to_form(user)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def submit(self, request):

        try:
            faculty = self.form_to_model(Faculty())
            self.get_service().save(faculty)

            self.form['error'] = False

            if self.form['id'] > 0:
                self.form['message'] = 'faculty Updated Successfully...!!!'
            else:
                self.form['message'] = 'faculty Added Successfully...!!!'

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def get_service(self):
        return FacultyService()

    def get_template(self):
        return 'faculty.html'
