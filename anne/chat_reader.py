# Annelies chat reader skeleton TikTok/YouTube/Facebook/Instagram
# filter spam, queue, donor name, language adapt, AI label
def handle(user,msg,gift=False):
    if gift: return f"Makasih ya {user} giftnya, ih baek banget"
    return f"Halo {user}, Anne baca ya: {msg}"
print(handle("kakak","halo",True))
