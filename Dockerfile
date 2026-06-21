#base image
FROM python:3.9

#workingdir
WORKDIR /ch3

#copy
COPY . /ch3

#run
RUN pip install -r requirements.txt

#port
EXPOSE 8501

#command
CMD ["streamlit", "run", "ch3.py", "--server.address=0.0.0.0"]