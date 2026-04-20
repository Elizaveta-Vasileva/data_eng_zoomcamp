# Question 1:
$ docker run -it --entrypoint bash python:3.13
Unable to find image 'python:3.13' locally
3.13: Pulling from library/python
96bfcf4354a0: Pull complete
ee3a0e7d77f0: Pull complete
8f6ad858d0a4: Pull complete
b012eb15dff0: Pull complete
8b0cb2e860d9: Pull complete
496167db4e39: Pull complete
8688d0f2f567: Pull complete
4b1eaf4bd967: Download complete
f211971f16f0: Download complete
Digest: sha256:e72b4f627448820e61a4d2d1854c0ec2df3a145a1a5d2c52306ec9f2091605b4
Status: Downloaded newer image for python:3.13
root@360be64c0c6e:/# pip --version
pip 25.3 from /usr/local/lib/python3.13/site-packages/pip (python 3.13)
root@360be64c0c6e:/# 

# Question 2: 