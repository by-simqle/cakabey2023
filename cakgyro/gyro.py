import serial

ser = serial.Serial('COM3', 115200)  # Port ve baud rate ayarlanır
print(ser.readline())


def read_data():
    datas = ser.readline().decode().rstrip()
    print(datas)
    datas = datas.split('\t')
    if len(datas) > 2:
        datas.remove(datas[1])
    nDatas = [float(x) for x in datas]
    return nDatas

