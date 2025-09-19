FROM python
WORKDIR /mypython

COPY main.py .
COPY user_info.txt .
EXPOSE 8000
CMD ["python","main.py"]