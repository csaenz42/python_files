guests = ['Rich Froning', 'Dave Ramsey', 'Francis Chan']

print(f'\n{guests[0]}, you have been an inspiration and motivation to pursuing fitness. Would you be inclined to attend a dinner party on December 23, 2026?')
print(f'\n{guests[1]}, I hope that this message finds you well and want to extend an invitation to a dinner party on December 23, 2026.  Please send a reply asap.')
print(f'\n{guests[2]}, you are hereby invited to a dinner party on December 23, 2026. Please reply at your earliest convenience.\n')

del guests[0]
print(guests)

guests.insert(0, 'Wemby')
print(guests)
print(f'\n{guests[0]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')  
print(f'\n{guests[1]}. We are still awaiting your response regarding the December 23 invitation.')
print(f'\n{guests[2]}. We await your reply regarding the dinner invitation that was sent to you.\n ')

for guest in guests:
    print(f'{guest}, We have indentified a larger seating area and will be sending out additional invitations.')

guests.insert(0, 'Gregg Popovich')
print(guests)
guests.insert(2, 'Steve Jobs')
print(guests)
guests.append('George Washington')
print(guests)

print(f'\n{guests[0]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')  
print(f'\n{guests[1]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')
print(f'\n{guests[2]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')
print(f'\n{guests[3]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')  
print(f'\n{guests[4]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap.')
print(f'\n{guests[5]}. You are hereby invited to attend a dinner party on December 23, 2026 as a result of your community impact and spirit.  Please reply with your response asap. \n')

for guest in guests:
    print(f'\n{guest}, We regret to inform you that our original "revised" seating arraingment that was supposed to allow us to seat additional people has fallen through.  We are only able to invite 2 people. We will be sending out revised notifications to each of you detailing the invitational decisions that have been made to accommodate for the new seating. We are sorry for the inconvenience.\n')

print(guests)

declined_invite = guests.pop(0)
print(guests)
print(f'\n{declined_invite}, given your decision to decline the invite for health reasons we have decided to remove you from the invitation listing.\n')

work_declined = guests.pop(0)
print(guests)
print(f'\n{work_declined}, we have removed you from the listing since you will not be available that evening due to work conditions.\n')

death_declined = guests.pop(0)
print(guests)
print(f'\n{death_declined} or to whom it may concern.  We did not know that you had passed away and are recinding your invitation given that it was a waste of paper to begin with.\n')

historical_decline = guests.pop(2)
print(guests)
print(f'\n{historical_decline}. You have been dead for centuries so we removed you from the invitaiton list. Uh, sorry.\n')

for guest in guests:
    print(f'{guest}, you are one of the two remaining guests that we have available seating for so see this as your final and definitive invitation to the dinner party on December 23, 2026. Please send us your reply asap.\n')
    
del guests[0]
print(guests)

del guests[0]
print(guests)