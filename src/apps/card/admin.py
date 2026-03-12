from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Card
from django.core.exceptions import ValidationError
import re
class CardResource(resources.ModelResource):
    class Meta:
        model = Card



    def before_import_row(self, row, **kwargs):
        print(row)
        card_row = str(row.get('card_number',''))
        card1 = re.sub(r'\D','',card_row)

        if len(card1) !=16:
            raise ValidationError(f"karta raqami notogri :{card_row}")
        
        row['card_number']=card1
        
        phone_row = str(row.get('phone',''))
        phone1 = re.sub(r'\D','',phone_row)

        if len(phone1) == 9:
            phone2 = f"+998{phone1}"

        elif len(phone1) ==12 and phone1.startswith('998'):
            phone2 = f"+{phone1}"

        else:
            raise ValidationError(f"telefon raqami notogri {phone_row}")
        
        row['phone']=phone2

@admin.register(Card)
class CardAdmin(ImportExportModelAdmin):
    resource_classes = [CardResource]
    list_display = ('format_card','format_phone','balance','status')  #,'expired'
    list_filter = ('status','phone','balance') #,'expired'


    def format_card(self,obj):
        return f"{obj.card_number[:4]} {obj.card_number[4:8]} {obj.card_number[8:12]} {obj.card_number[12:16]}"
    

    def format_phone(self,obj):
        return f"{obj.phone[:4]} ({obj.phone[4:6]}) {obj.phone[6:9]}-{obj.phone[9:11]}-{obj.phone[11:13]}"