staff_data = [
]

staff_id_gain = 100

while True:

    print()
    print("="*50)
    print("Quan ly nhan su")
    print("="*50)
    print()

    print("1. Them nhan vien moi")
    print("2. Danh sach nhan vien")
    print("3. Xoa nhan vien khoi he thong")
    print("4. Thoat chuong trinh")

    print()

    p_choice = input("Nhap so muon chon: ").strip()
    
    if not p_choice.isdigit():
        print("Phai nhap vao so nguyen!")
        continue
    
    match p_choice:
        case "1":
            print("\nTHEM NHAN VIEN MOI\n")
            p_id = staff_id_gain
            
            p_name = input("Nhap ten: ").strip()
            if not p_name:
                print("Ten khong duoc de trong")
                continue
                
            p_salary_str = input("Nhap muc luong: ").strip()
            
            if not p_salary_str:
                print("Muc luong khong duoc de trong")
                continue
                
            if not p_salary_str.replace('.', '', 1).isdigit():
                print("Muc luong phai la so hop le")
                continue
                
     
            p_salary = float(p_salary_str)
            if p_salary <= 0:
                print("Muc luong phai lon hon 0")
                continue

   
            staff_data.append({
                'id': p_id,
                'name': p_name,
                'salary': p_salary
            })

            staff_id_gain += 1

            print(f"\nThem nhan vien thanh cong! ID: {p_id}")
            
        case "2":
            if not staff_data:
                print("\nChua co du lieu nhan su!!!")
                continue

            print("\nDANH SACH NV\n")

            print(f"{'ID':<10} | {'TEN NHAN VIEN':<25} | {'MUC LUONG':<20}")

            print("-"*60)

            for table in staff_data:
                print(f"{table['id']:<10} | {table['name']:<25} | {table['salary']:<20,}")        
            
        case "3":
            print("\nXOA NHAN VIEN\n")

            delete_id = input("Nhap id muon xoa: ").strip()


            if not delete_id.isdigit():
                print("ID phai la so nguyen")
                continue

            delete_id = int(delete_id)
            found_id = False

            for index in staff_data:
                if delete_id == index['id']:
                    staff_data.remove(index)
                    print(f"Da xoa nhan vien ID [{delete_id}] thanh cong !")
                    found_id = True
                    break
            if not found_id:
                print("Khong tim thay nhan vien de xoa!")
            
        case "4":
            print("\nThoat he thong!\n")
            break
        case _:
            print("Nhap sai yeu cau! moi nhap lai.")