def toplama(a, b):
    print('Sonuç: ' , a + b)
def cikarma(a, b):
    print('Sonuç: ', a - b)
def carpma(a, b):
    print('Sonuç:', a * b)
    
def bolme(a, b):

    if b == 0:
        print("Hata: 0'a bölünemez")
        
    else:
        print('Sonuç:', a / b)

    
    

    

while True:
    print('==============================')
    print('        Hesap Makinesi        ')
    print('1 -  Toplama')
    print('2 -  Çıkarma')
    print('3 -  Çarpma')
    print('4 -  Bölme')
    print('5 -  Çıkış')
    print('==============================')

    secim = input('Seçiminizi girin: ')
    if secim == '5':
        print('Programdan Çıkılıyor.')
        break
    if secim in ['1', '2', '3', '4']:
        a = float(input('1.sayıyı giriniz: '))
        b = float(input('2.Sayıyı giriniz: '))

        if secim == '1':
            toplama(a, b)
        elif secim == '2':
            cikarma(a ,b)
        elif secim == '3':
            carpma(a, b)
        elif secim == '4':
            bolme(a, b)
        


        
                  




