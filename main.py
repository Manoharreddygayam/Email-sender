import send_single_email
import send_bulk_emails


# main start
if __name__ == "__main__" :
    print("select type emails send\n 1. single email send\n 2. Bulk email send")
    choice=int(input("please select your type of email send:"))
    subject = input("Enter subject of email:")
    body = input("Enter body of email:")
    if choice==1:
        reciver_email = input("Enter reciver email address:")
        # send single main function call
        send_single_email.single_sender(to_email=reciver_email, subject=subject, body=body)
    elif choice==2:
        reciver_email_list=list(input("enter all emails seperated by comma:").split(","))
        # send bulk emails function
        send_bulk_emails.send_bulk_emails(emails=reciver_email_list, subject=subject, body=body)

    

