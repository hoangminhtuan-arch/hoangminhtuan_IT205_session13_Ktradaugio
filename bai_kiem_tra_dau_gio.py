vehicle = [
         {
         	"id": 1, 
         	"type": 'Xe may',
         	"owner": 'Nguyen Van A',
         },
         {
         	"id": 2, 
         	"type": 'O to',
         	"owner": 'Tran Van B',
         }
]

while True:
    choice = input('''
=======================================                   
QUẢN LÝ BAI XE - SMART PARKING
=======================================
1. Thêm xe mới vào bãi
2. Hien thị danh sách xe trong bãi
3. Tim kiem xe theo mã (id)
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoát chương trinh
=======================================
Nhập lựa chọn của bạn (1-5): ''')
    match choice:
        case "1":
            if(len(vehicle) == 0):
                print("Danh sach xe dang rong!")
                continue
            while True:
                input_type = input("Nhap loai xe: ").strip()
                if(input_type != []):
                    break
                else:
                    print("Khong duoc de trong!")

            while True:
                input_owner = input("Nhap chu xe: ").strip().title()
                if(input_owner != []):
                    break
                else:
                    print("Khong duoc de trong!")

            new_obj = {
         	"id": len(vehicle) + 1, 
         	"type": input_type,
         	"owner": input_owner,
         }
            vehicle.append(new_obj)

            print("Them moi thanh cong!")
        case "2":
            if(len(vehicle) == 0):
                print("Danh sach xe dang rong!")
                continue
            
            print(f"{'ID':<5} | {'Loai xe':<10} | {'Chu xe'}")
            print('='*40)
            for i,v in enumerate(vehicle):
                print(f"{v['id']:<5} | {v['type']:<10} | {v['owner']}")

            print('='*40)
        case "3":
            found = False
            while True:
                try:
                    id_find = int(input("Nhap ID can tim kiem: "))
                    break
                except:
                    print("Khong duoc nhap chu!")    
            
            for i,v in enumerate(vehicle):
                if(v["id"] == id_find):
                    print(v)
                    found = True
                    break

            if not found:
                print(f"Không tìm thấy xe có ID {id_find}!")
        case "4":
            found = False
            while True:
                try:
                    id_deleted = int(input("Nhap ID can xoa: "))
                    break
                except:
                    print("Khong duoc nhap chu!")  

            for i,v in enumerate(vehicle):
                if(v["id"] == id_deleted):
                    vehicle.remove(v)
                    print(f"Da xoa xe co ID {v['id']}")
                    found = True
                    break
            if not found:
                print("Không tìm thấy xe để xóa!")
        case "5":
            print("Thoat chuong trinh!!!")
            break
        case _:
            print("Vui long nhap tu (1-5): ")

                    
