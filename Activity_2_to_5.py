# Lowercase Text Scan of Shakespeare Txt File.
# Activity 2 to 5.


shakespeartext = ''
print('[ Running lowercase scan of "t8.shakespeare.txt" ]')
with open('t8.shakespeare.txt', 'r') as f_var:
    shakespeartext = shakespeartext + f_var.read()
    
str(shakespeartext)

# ============================================================

def text_cleaner(shakespeartext):
    
    shakespeartext = shakespeartext.replace('\n', ' ')
    shakespeartext = shakespeartext.replace('\t', ' ')
    shakespeartext = shakespeartext.replace('\r', ' ')
    shakespeartext = shakespeartext.replace(',', ' ')
    shakespeartext = shakespeartext.replace(';', ' ')
    shakespeartext = shakespeartext.replace(':', ' ')
    shakespeartext = shakespeartext.replace('.', ' ')
    shakespeartext = shakespeartext.replace('?', ' ')
    shakespeartext = shakespeartext.replace('!', ' ')
    shakespeartext = shakespeartext.replace('#', ' ')
    shakespeartext = shakespeartext.replace('*', ' ')
    shakespeartext = shakespeartext.replace('-', ' ')
    shakespeartext = shakespeartext.replace('@', ' ')
    shakespeartext = shakespeartext.replace(' ', ' ')
    return shakespeartext

# ============================================================

def shakespear_to_list(shakespeartext):
    renewed_list = shakespeartext.split(' ') 
    return renewed_list

shakespeartext = text_cleaner(shakespeartext)
renewed_list = shakespear_to_list(shakespeartext)
renewed_dictionary = {}

# ============================================================

# [ First Loop ]
for eachmember in renewed_list:
    renewed_dictionary.setdefault(eachmember, 0)
    
# [ Loop Again ]
for eachmember in renewed_list:
    renewed_dictionary[eachmember] = renewed_dictionary[eachmember] + 1
    
# [ Sorter ] 
alpha_sorter = sorted(renewed_dictionary)

f = open("lowercase_wordcount.txt", "a") 
for eachmember in alpha_sorter:
    f.write(f'{eachmember.lower()} : {renewed_dictionary[eachmember]}\n')
print("[ Scan Complete ]")
