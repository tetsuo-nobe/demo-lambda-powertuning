import numpy 

def lambda_handler(event, context):
    
    numpy.dot(
        numpy.random.rand(1000, 1000).astype(numpy.float32),
        numpy.random.rand(1000, 1000).astype(numpy.float32)
    )