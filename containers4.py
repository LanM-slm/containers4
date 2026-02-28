#n = int(input('Enter a number: '))
#m = []
#
#a, b = 1, 1
#
#for el in range(n):
#    a, b = b, a + b
#    m.append(b)
#
#print(m)


#word = input('Enter a sentence: ').lower()
#m = []
#
#for el in word:
#    if not el in 'aioue' and el != ' ':
#        m.append(el)
#
#m.reverse()
#print(m)


#word = input('Enter a sentence: ').lower()
#letter = input('Enter a letter: ').lower()
#word1 = word.split()
#m = []
#
#for el in word1:
#    for j in el:
#        if j == letter:
#            m.append(el)
#
#print(m)


#m = [2, 'hello', 67, 89, [9, 6, 6785367], 'world']
#count = 0
#n = []
#
#for el in m:
#    if str(el).isdigit():
#        count += el
#    
#for j in m[4]:
#    if str(j).isdigit():
#        count += j
#
#print(count)


#n = int(input('Enter a number: '))
#m = int(input('Enter a number: '))
#k = []
#
#for el in range(n, m):
#   if el < 2:
#        continue
#
#    is_prime = True
#
#    for j in range(2, el):
#        if el % j == 0:
#            is_prime = False
#            break
#
#    if is_prime:
#        k.append(el)
#
#print(k)
















