import logging
from logging.handlers import RotatingFileHandler

fm="%(levelname)s: %(name)s | %(asctime)s | %(filename)s"
format=logging.Formatter(fm)
handler=RotatingFileHandler(
filename="oop.log",
maxBytes=1024*1024, #mb
encoding="utf-8",
backupCount=3)
logger=logging.getLogger("logging_oop")
logger.setLevel(logging.DEBUG)
file=logging.FileHandler("oop.log")
file.setFormatter(format)
stream=logging.StreamHandler()
stream.setFormatter(format)
logger.addHandler(file)
logger.addHandler(stream)
logger.addHandler(handler)



class Error(Exception):
    def __init__(self,reson):
        self.reson=reson
        super().__init__(f"ERROR IS:{reson}")


class Product:
    def __init__(self,id,title,price,stock,Store):
        self.id=id
        self.title=title
        self.set_price(price)
        self.stock=stock
        self.store=Store
    def __str__(self):
        return f"product info : title:{self.title} , price:{self.__price} , stock:{self.stock} "
    def set_price(self,price):
        if price<0:
            logger.error("Price cannot be negative")
            raise Error("Price cannot be negative")
        self.__price=price
        self.store.AddProduct(self)
    def update_price(self,new_price):
        if new_price<=0:
            logger.error("New price must be greater than 0")
            raise Error("New price must be greater than 0")
        self.__price=new_price
        logger.info(f"new_price:{self.__price}")
    def update_stock(self,stock):
        if self.stock+stock<0:
            logger.error("Not enough stock to remove")
            raise Error("Not enough stock to remove")
        self.stock+=stock
    def get_price(self):
        return self.__price
   


class Walet():
    def __init__(self,walet):
        self.set_money(walet)
    def set_money(self,money):
        if money<0:
            logger.error("Wallet cannot be negative")
            raise Error("Wallet cannot be negative")
        self.__walet=money
    def update_walet(self,money):
        if self.__walet+money<0:
            logger.error("Insufficient funds in wallet")
            raise Error("Insufficient funds in wallet")
        self.__walet+=money
        
    def get_walet(self):
        return self.__walet

class Cartitem:
    def __init__(self,pro,qty):
        self.pro=pro
        self.qty=qty
    def get_total(self):
        return self.pro.get_price()*self.qty
    def update_qty(self,qty):
        self.qty+=qty
    def __str__(self):
        return f"{self.pro.title} x {self.qty} -> {self.get_total()}"
    

class Customer:
    def __init__(self,name,walet):
        self.name=name
        self.walet=Walet(walet)
        self.cart=[]
    def add_to_cart(self,pro,qty):
        if pro.stock<qty:
            logger.error("Not enough stock to add to cart")
            raise Error("Not enough stock to add to cart")
        for item in self.cart:
            if item.pro==pro:
                logging.error("item already in cart, use update_qty instead")
                raise Error("item already in cart, use update_qty instead")
        item=Cartitem(pro,qty)
        self.cart.append(item) 
    def remove_from_cart(self,pro):
        for item in self.cart:
            if item.pro==pro:
                self.cart.remove(item)
                logger.info(f"cust:remove_old_pro{self.cart}")
                return
    def update_sqy(self,pro,new_qty):
        for item in self.cart:
            if item.pro==pro:
                item.update_qty(new_qty)
    def check_enough_money(self,money):
        if self.walet.get_walet()<money:
            logger.error("Insufficient funds to complete purchase")
            raise Error("Insufficient funds to complete purchase")
    def buy(self,Store):
        if not self.cart:
            logger.error("cart is empty")
            raise Error("cart is empty")
        orders=Order(self,self.cart,Store)
        orders.calculation()
        orders.completorder()


class Order:
    def __init__(self,customer,items,Store):
        self.customer=customer
        self.items=items
        self.status="pending"  
        self.TotalPrice=0
        self.store=Store
    def calculation(self):
        self.TotalPrice=0
        for item in self.items:
            self.TotalPrice+=item.get_total()
            item.pro.update_stock(-item.qty)
        self.customer.walet.update_walet(-self.TotalPrice)
    def completorder(self):
        self.status="completed"
        self.store.AddCustomer(self.customer)
        self.store.addorder(self)
        logger.debug("start completed")
        
        
class Store:
    def __init__(self):
        self.products=[]
        self.member=[]
        self.ordery=[]
    def addorder(self,ord_info):
        self.ordery.append(ord_info)
    def AddProduct(self,pro):
        for product in self.products:
            if product.title==pro.title:
                logger.info("product exsist")
                break
        else:
            self.products.append(pro)
    def AddCustomer(self,custom):
        for mem in self.member:
            if custom.name==mem.name:
                logger.info("customer_exsist")
                break
        else:
            self.member.append(custom)

