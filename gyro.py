import serial


class Sensor:
    def __init__(self, test=False):
        self.test = test
        port = 'COM3'
        baudrate = 115200
        if self.test is False:
            self.ser = serial.Serial(port, baudrate)

    def read_data(self):
        if self.test is False:
            try:
                datas = self.ser.readline().decode().rstrip()
                datas = datas.split('\t')
                if len(datas) > 2:
                    datas.remove(datas[1])
                datas = [float(x) for x in datas]
                return datas
            except serial.SerialException or UnicodeDecodeError or ValueError:
                print("Error reading data")
                return [0, 0]
        else:
            return [13.44, 33.06]


'''

def kalibrasyon():
    x_max = -91
    x_min = 91
    y_max = -91
    y_min = 91

    # Önce birkaç saniye veri toplayarak sensörden gelen ilk yüksek değerleri atlayalım
    for i in range(500):
        data = read_data()
        print(data, "\tVerinin Düzgün Akması Bekleniyor...")
        time.sleep(0.001)

    # Daha sonra gerçek kalibrasyon işlemi için veri toplayalım
    for i in range(1000):
        data = read_data()
        x_out = data[0]
        y_out = data[1]

        if x_out > x_max:
            x_max = x_out
        if x_out < x_min:
            x_min = x_out
        if y_out > y_max:
            y_max = y_out
        if y_out < y_min:
            y_min = y_out

        time.sleep(0.001)

    x_offset = (x_max + x_min) / 2
    y_offset = (y_max + y_min) / 2
    return x_offset, y_offset

'''
