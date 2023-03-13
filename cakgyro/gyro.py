import time
import serial
import datetime
import os

try:
    ser = serial.Serial('COM5', 115200)
except serial.SerialException as e:
    directory = "logs"
    now = datetime.datetime.now()
    user_name = os.environ["USERNAME"]
    file_name = f"error_{now.date()}_{now.time().strftime('%H-%M-%S')}.cak"
    try:
        os.mkdir(directory)
    except FileExistsError:
        pass
    final_path = os.path.join(os.getcwd(), directory, file_name)
    with open(final_path, 'w', encoding="utf-8") as f:
        f.write(f"{now}: Error: {e}")
        print(final_path)




def read_data():
    try:
        datas = ser.readline().decode().rstrip()
        print(datas)
        datas = datas.split('\t')
        if len(datas) > 2:
            datas.remove(datas[1])
        nDatas = [float(x) for x in datas]
        return nDatas
    except:
        print("Error reading data")
        return [0, 0]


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
