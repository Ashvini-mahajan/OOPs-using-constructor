# class Haircare:
#     def __init__(self,sham,condi):
#         self.shampoo = sham
#         self.conditioner = condi
#     def washing(self):
#         print(self.shampoo,self.conditioner)

# H1 = Haircare("sunsilk","sunsilk conditioner")
# H2 = Haircare("loreal","loreal conditioner")
# H3 = Haircare("dove","dove smootthning conditioner")

# print(H3.conditioner)
# H1.washing()
# H2.washing()

# # 2nd class
# class Cupboard:
#     def __init__(self,hand,door):
#         self.handle = hand
#         self.door = door
#     def opening(self):
#         print(self.handle,self.door)
# C1 = Cupboard("iron handle","iron door")
# C2 = Cupboard("wooden handel","wooden door")

# print(C1.door)
# C1.opening()
# C2.opening()

# #3 rd class
# class Cleaning:
#     def __init__(self,flcl,bathcl,mirrocl):
#         self.floor_cleaner = flcl
#         self.bathroom_cleaner = bathcl
#         self.mirror_cleaner = mirrocl
#     def surface(self):
#         print(self.floor_cleaner,self.bathroom_cleaner,self.mirror_cleaner)
# C1 = Cleaning("lizol","harpic","colin")
# C2 = Cleaning("mr cleaner","sani fresh","presto")

# print(C2.bathroom_cleaner)
# C1.surface()
# C2.surface()

# 4 th class
# class Singer:
#     def __init__(self,mar,hind,guj):
#         self.marathi_singer = mar
#         self.hindi_singer = hind
#         self.gujarati_singer = guj
#     def singing(self):
#         print(self.marathi_singer,self.hindi_singer,self.gujarati_singer)
# S1 = Singer("sanju rathod","arijit singh","kinjal dave")
# S2 = Singer("sonali sonawane","shreya ghoshal","geeta rabari")
# S3 = Singer("ajay_atul","darshan raval","aditya gadhvi")

# print(S2.marathi_singer)
# S1.singing()
# S2.singing()
# S3.singing()

# 5th class
class Products:
    def __init__(self,skica,hairca):
        self.skin_care = skica
        self.hair_care = hairca
    def display_details(self):
        print(self.skin_care,self.hair_care)
P1 = Products("moisturizer","shampoo")
P2 = Products("toner","serum")

print(P2.skin_care)
P1.display_details()
P2.display_details()










   