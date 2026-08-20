def calc_gst(billamt,taxrate=18): 
    """
    float billamt,float taxrate --> calculates gst on taxrate
    """
    gst = float(billamt)*float(taxrate)/100
    return gst

def calc_discount(billamt):
    slabs = {'slabs 1':0,'slab 2':.10,'slab 3':.15}

    if billamt ==0:
        return 0

    if billamt <= 1000:
        return billamt*slabs.get('slabs 1')
    elif billamt > 1000 and billamt <= 5000:
        return billamt*slabs.get('slab 2')
    elif billamt > 5000:
        return billamt*slabs.get('slab 3')
