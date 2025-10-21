import json 

buses={
    "BRTS":{
        '4D':{
            'name' :'LD Engineering College TO Amba Township',
            'route':['LD Engg. College', 'Gulbai Tekra Approach', 'Panjrapole Char Rasta', 'L Colony', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Jaimangal', 'Shastrinagar', 'Pragatinagar', 'Akhbarnagar', 'Bhavsar Hostel', 'Ranip Cross Road', 'R.T.O.Circle', 'Sabarmati Power House', 'Rathi Apartment', 'Sabarmati Municipal Swimming Pool', 'Sabarmati Police Station', 'Motera Cross Road', 'Visat Gandhinagar Junction', 'Ongc Avani Bhavan', 'Jantanagar', 'Shiv Shaktinagar', 'Chandkheda Gam', 'Sarthi Bungalows', 'DCIS Circle (Zundal Circle)','Kalpataru Park', 'Swagat City', 'Adalaj Circle', 'Adalaj S.T. Stand', 'Trimandir', 'Amba Township']
              },
        '4U':{
            'name':'Amba Township TO LD Engineering College',
            'route':['Amba Township', 'Trimandir', 'Adalaj S.T. Stand', 'Adalaj Circle', 'Swagat City', 'Kalpataru Park','DCIS Circle(Zundal Circle)','Sarthi Bungalow', 'Chandkheda', 'Shiv Shaktinagar', 'Jantanagar', 'Ongc Avani Bhavan', 'Visat Gandhinagar Junction', 'Motera Cross Road', 'Sabarmati Police Station', 'Sabarmati Municipal Swimming Pool', 'Rathi Apartment', 'Sabarmati Power House', 'R.T.O Circle', 'Ranip Cross Road', 'Bhavsar Hostel', 'Akhbarnagar', 'Pragatinagar', 'Shastrinagar', 'Jaimangal', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'L Colony', 'Panjrapole Char Rasta', 'Gulbai Tekra Approach', 'LD Engg. College']
        },
        '1D':{
            'name':'Maninagar TO Ghuma Gam',
            'route':['Maninagar', 'Swaminarayan Mandir', 'Jawahar Chowk', 'Bhairavnath Road', 'Mira Cinema Char Rasta', 'Kankariya Telephone Exchange', 'Swaminarayan College', 'Vaikunth Dham Mandir', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Dharnidhar Derasar', 'Manekbaug', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Jodhpur Char Rasta', 'Star Bazaar', 'ISRO', 'Ramdevnagar', 'ISKCON Cross Road', 'ISKCON Mandir', 'Antariksh Colony', 'Ashok Vatika', 'Jayantilal Park', 'Swagat Bungalow', 'Ambli Gam', 'Bopal Approach', 'Samarpan Bungalows', 'Bhavya Park', 'Sterling City', 'Bopal Gam', 'Little Wings', 'Ghuma Gam']
        },
        '1U':{
            'name':'Ghuma Gam TO Maninagar',
            'route':['Ghuma Gam', 'Little Wings', 'Bopal Gam', 'Sterling City', 'Bhavya Park', 'Samarpan Bungalows', 'Bopal Approach', 'Ambli Gam', 'Swagat Bungalow', 'Jayantilal Park', 'Ashok Vatika', 'Antariksh Colony', 'ISKCON Mandir', 'ISKCON Cross Road', 'Ramdevnagar', 'ISRO', 'Star Bazaar', 'Jodhpur Char Rasta', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'Manekbaug', 'Dharnidhar Derasar', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Vaikunth Dham Mandir', 'Swaminarayan College', 'Kankariya Telephone Exchange', 'Kankariya Lake Shukla Dada Chowk', 'Rambaug', 'Maninagar Char Rasta', 'Maninagar']
        },
        '3D':{
            'name':'Maninagar TO RTO Circle',
            'route':['Maninagar', 'Swaminarayan Mandir', 'Jawahar Chowk', 'Bhairavnath Road', 'Mira Cinema Char Rasta', 'Kankariya Telephone Exchange', 'Swaminarayan College', 'Vaikunth Dham Mandir', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Dharnidhar Derasar', 'Manekbaug', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Jaimangal', 'Shastrinagar', 'Pragatinagar', 'Akhbarnagar', 'Bhavsar Hostel', 'Ranip Cross Road', 'R.T.O Circle']
        },
        '3U':{
            'name':'RTO Circle TO Maninagar',
            'route':['R.T.O Circle', 'Ranip Cross Road', 'Bhavsar Hostel', 'Akhbarnagar', 'Pragatinagar', 'Shastrinagar', 'Jaimangal', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'Manekbaug', 'Dharnidhar Derasar', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Vaikunth Dham Mandir', 'Swaminarayan College', 'Kankariya Telephone Exchange', 'Kankariya Lake Shukla Dada Chow', 'Rambaug', 'Maninagar Char Rasta', 'Maninagar']
        },
        '101':{
            'name':'RTO(Circular)',
            'route':['R.T.O Circle', 'Ranip Cross Road', 'N R Patel Park', 'Ramapir No Tekaro', 'Juna Vadaj', 'Gurudwara', 'Hanumanpura', 'Sarkari Litho Press', 'Sarkari Litho Press Cabin', 'Delhi Darwaja', 'Prem Darwaja', 'Kalupur Ghee Bazar', 'Kalupur', 'Sarangpur Darwaja', 'Karnamukteshwar Mahadev', 'Raipur Darwaja', 'Astodiya Darwaja', 'Geeta Mandir', 'Bhulabhai Park', 'Mangal Park', 'Swaminarayan College', 'Vaikunth Dham Mandir', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Dharnidhar Derasar', 'Manekbaug', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Jaimangal', 'Shastrinagar', 'Pragatinagar', 'Akhbarnagar', 'Bhavsar Hostel', 'Ranip Cross Road', 'R.T.O Circle']
        },
        '201':{
            'name':'RTO(Anti-Circular)',
            'route':['R.T.O Circle', 'Ranip Cross Road', 'Bhavsar Hostel', 'Akhbarnagar', 'Pragatinagar', 'Shastrinagar', 'Jaimangal', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'Manekbaug', 'Dharnidhar Derasar', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Vaikunth Dham Mandir', 'Swaminarayan College', 'Mangal Park', 'Bhulabhai Park', 'Geeta Mandir', 'Raipur Darwaja', 'Karnamukteshwar Mahadev', 'Sarangpur Darwaja', 'Kalupur', 'Prem Darwaja', 'Delhi Darwaja', 'Sarkari Litho Press Cabin', 'Sarkari Litho Press', 'Hanumanpura', 'Gurudwara', 'Juna Vadaj', 'Ramapir No Tekaro', 'N R Patel Park', 'Ranip Cross Road', 'R.T.O Circle']
        },
        '12D':{
            'name':'Rameshwar Park TO RTO Circle',
            'route':['Rameshwar Park', 'Ram Rajya Nagar', 'Rabari Colony', 'Jogeshwari Society', 'Purvdeep Society', 'CTM Cross Road', 'Express Highway Junction', 'Jashodanagar Char Rasta', 'Ghodasar', 'Isanpur', 'Mukesh Industries', 'Narol', 'Kashiram Textiles', 'BRTS Workshop', 'Chandola Lake', 'Chhipa Society', 'Danilimda Road', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Dharnidhar Derasar', 'Manekbaug', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Jaimangal', 'Shastrinagar', 'Pragatinagar', 'Akhbarnagar', 'Bhavsar Hostel', 'Ranip Cross Road', 'R.T.O Circle']
        },
        '12U':{
            'name':'RTO Circle TO Rameshwar Park',
            'route':['R.T.O Circle', 'Ranip Cross Road', 'Bhavsar Hostel', 'Akhbarnagar', 'Pragatinagar', 'Shastrinagar', 'Jaimangal', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'Manekbaug', 'Dharnidhar Derasar', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Danilimda Road', 'Chhipa Society', 'Chandola Lake', 'BRTS Workshop', 'Kashiram Textiles', 'Narol', 'Mukesh Industries', 'Isanpur', 'Ghodasar', 'Jashodanagar Char Rasta', 'Express Highway Junction', 'CTM Cross Road', 'Purvdeep Society', 'Jogeshwari Society', 'Rabari Colony', 'Ram Rajya Nagar', 'Rameshwar Park']
        },
        '17D':{
            'name':'Nehrunagar TO South Bopal',
            'route':['Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Jodhpur Char Rasta', 'Star Bazaar', 'ISRO', 'Ramdevnagar', 'ISKCON Cross Road', 'ISKCON Mandir', 'Antariksh Colony', 'Ashok Vatika', 'Jayantilal Park', 'Swagat Bungalow', 'Ambli Gam', 'Bopal Approach', 'Samarpan Bungalows', 'Bhavya Park', 'Sterling City', 'Bopal Gam', 'Basant Bahar', 'Chittavan', 'SOBO Center', 'Sukhasan Char Rasta', 'South Bopal BRTS Terminus']
        },
        '17U':{
            'name':'South Bopal TO Nehrunagar',
            'route':['South Bopal BRTS Terminus', 'Sukhasan Char Rasta', 'SOBO Center', 'Chittavan', 'Basant Bahar', 'Bopal Gam', 'Sterling City', 'Bhavya Park', 'Samarpan Bungalows', 'Bopal Approach', 'Ambli Gam', 'Swagat Bungalow', 'Jayantilal Park', 'Ashok Vatika', 'Antariksh Colony', 'ISKCON Mandir', 'ISKCON Cross Road', 'Ramdevnagar', 'ISRO', 'Star Bazaar', 'Jodhpur Char Rasta', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar']
        },
        '16D':{
            'name':'Nehrunagar TO Sanand Circle',
            'route':['Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Jodhpur Char Rasta', 'Star Bazaar', 'ISRO', 'Ramdevnagar', 'ISKCON Cross Road', 'Karnavati Club', 'Prahalad Nagar Cross Road', 'Makarba Road', 'Sanand Circle']
        },
        '16U':{
            'name':'Sanand Circle TO Nehrunagar',
            'route':['Sanand Circle', 'Makarba Road', 'Prahalad Nagar Cross Road', 'Karnavati Club', 'ISKCON Cross Road', 'Ramdevnagar', 'ISRO', 'Star Bazaar', 'Jodhpur Char Rasta', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar']
        },
        '11D':{
            'name':'Odhav Ring Road TO LD Engineering College',
            'route':['SP Ring Road Approach', 'Odhav Talav', 'Morlidhar Society', 'Chhotalal ni Chali', 'Vallabh Nagar', 'Odhav Fire Station', 'Grid Station', 'Soni ni Chali B', 'Ajit Mill Char Rasta', 'Soma Textiles', 'Narayana Hospital', 'Rakhiyal Char Rasta', 'Patel Mills', 'Sarangpur Darwaja', 'Karnamukteshwar Mahadev', 'Raipur Darwaja', 'Astodiya Darwaja', 'Astodiya Chakala', 'Municipal Corporation Office', 'Raikhad Char Rasta', 'Lokamanya Tilak Bag', 'MJ Library', 'Law Garden', 'Vasundhara Society', 'LD Engg. College']
        },
        '11U':{
            'name':'LD Engineering College TO Odhav Ring Road',
            'route':['LD Engg. College', 'Vasundhara Society', 'Law Garden', 'MJ Library', 'Lokamanya Tilak Bag', 'Raikhad Char Rasta', 'Municipal Corporation Office', 'Astodiya Chakala', 'Astodiya Darwaja', 'Raipur Darwaja', 'Karnamukteshwar Mahadev', 'Sarangpur Darwaja', 'Patel Mills', 'Rakhiyal Char Rasta', 'Narayana Hospital', 'Soma Textiles', 'Ajit Mill Char Rasta', 'Soni ni Chali B', 'Grid Station', 'Odhav Fire Station', 'Vallabh Nagar', 'Chhotalal ni Chali', 'Morlidhar Society', 'Odhav Talav', 'SP Ring Road Approach']
        },
        '9D':{
            'name':'Maninagar TO Gota Vasant Nagar Township',
            'route':['Maninagar', 'Swaminarayan Mandir', 'Jawahar Chowk', 'Bhairavnath Road', 'Mira Cinema Char Rasta', 'Kankariya Telephone Exchange', 'Mangal Park', 'Bhulabhai Park', 'Geeta Mandir', 'Astodiya Darwaja', 'Astodiya Chakala', 'Municipal Corporation Office', 'Raikhad Char Rasta', 'Lokamanya Tilak Bag', 'MJ Library', 'Law Garden', 'Vasundhara Society', 'LD Engg. College', 'Gulbai Tekra Approach', 'Panjrapole Char Rasta', 'L Colony', 'Nehrunagar', 'Jhansi Ki Rani', 'Shivranjani', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Parasnagar', 'Parshwanath Jain Mandir', 'Bhuyangdev', 'Sattadhar Char Rasta', 'Sola Bridge', 'Science City Approach', 'Gujarat High Court', 'Sola Bhagwat', 'Gota Cross Road', 'Gota Vasant Nagar Township']
        },
        '9U':{
            'name':'Gota Vasant Nagar Township TO Maninagar',
            'route':['Gota Vasant Nagar Township', 'Gota Cross Road', 'Sola Bhagwat', 'Gujarat High Court',  'Sola Bridge', 'Sattadhar Char Rasta', 'Bhuyangdev', 'Parshwanath Jain Mandir', 'Parasnagar', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Shivranjani', 'Jhansi Ki Rani', 'Nehrunagar', 'L Colony', 'Panjrapole Char Rasta', 'Gulbai Tekra Approach', 'LD Engg. College', 'Vasundhara Society', 'Law Garden', 'MJ Library', 'Lokamanya Tilak Bag', 'Raikhad Char Rasta', 'Municipal Corporation Office', 'Astodiya Chakala',  'Geeta Mandir', 'Bhulabhai Park', 'Mangal Park', 'Kankariya Telephone Exchange', 'Kankariya Lake Shukla Dada Chowk','Rambaug','Maninagar Char Rasta', 'Maninagar']
        },
        '15D':{
            'name':'ISKCON Cross Road TO Ahmedabad Domestic Airport',
            'route':['ISKCON Cross Road', 'Ramdevnagar', 'ISRO', 'Star Bazaar', 'Jodhpur Char Rasta', 'Himmatlal Park', 'Andhjan Mandal', 'University', 'Memnagar', 'Shree Valinath Chowk', 'Sola Cross Road', 'Jaimangal', 'Shastrinagar', 'Pragatinagar', 'Akhbarnagar', 'Bhavsar Hostel', 'Ranip Cross Road', 'R.T.O Extension', 'Naranghat', 'Gayatri Mandir', 'Hanuman Camp','Airport Circle', 'Ahmedabad Domestic Airport']
        },
        '15U':{
            'name':' Ahmedabad Domestic Airport TO ISKCON Cross Road',
            'route':['Ahmedabad Domestic Airport','Airport Circle', 'Hanuman Camp', 'Gayatri Mandir', 'Naranghat', 'R.T.O Extension', 'Ranip Cross Road', 'Bhavsar Hostel', 'Akhbarnagar', 'Pragatinagar', 'Shastrinagar', 'Jaimangal', 'Sola Cross Road', 'Shree Valinath Chowk', 'Memnagar', 'University', 'Andhjan Mandal', 'Himmatlal Park', 'Jodhpur Char Rasta', 'Star Bazaar', 'ISRO', 'Ramdevnagar', 'ISKCON Cross Road']
        },
        '18U':{
            'name':'Ahmedabad Domestic Airport TO Maninagar',
            'route':['Ahmedabad Domestic Airport', 'Airport Circle', 'Hanuman Camp', 'Civil Hospital', 'Kalupur Ghee Bazar', 'Kalupur', 'Sarangpur Darwaja', 'Karnamukteshwar Mahadev', 'Raipur Darwaja', 'Astodiya Darwaja', 'Geeta Mandir', 'Bhulabhai Park', 'Mangal Park', 'Kankariya Telephone Exchange', 'Kankariya Lake Shukla Dada Chowk', 'Rambaug', 'Maninagar Char Rasta', 'Maninagar']
        },
        '18D':{
            'name':'Maninagar TO Ahmedabad Domestic Airport',
            'route':['Maninagar', 'Swaminarayan Mandir', 'Jawahar Chowk', 'Bhairavnath Road', 'Mira Cinema Char Rasta', 'Kankariya Telephone Exchange', 'Mangal Park', 'Bhulabhai Park', 'Geeta Mandir', 'Raipur Darwaja', 'Karnamukteshwar Mahadev', 'Sarangpur Darwaja', 'Kalupur', 'Civil Hospital', 'Hanuman Camp', 'Airport Circle', 'Ahmedabad Domestic Airport']
        },
        '5D':{
            'name':'Hanspura Ring Road TO Vasna',
            'route':['Hanspura Ring Road', 'Hanspura Gam', 'Sthapatya Eligance', 'G.E.B (Naroda)', 'Swaminarayan Park', 'Haridarshan Char Rasta', 'Muktidham Naroda', 'Naroda Bazaar', 'Naroda Gam', 'Bethak', 'Naroda S. T. Workshop', 'Dhanush Dhari Mandir', 'Krishna nagar', 'Vijay Park', 'Hirawadi', 'Thakkar Nagar Approach', 'Lilanagar', 'Bapu Nagar Approach', 'Viratnagar', 'Soni ni Chali', 'Geeta Gauri Cinema', 'Rameshwar Park', 'Ram Rajya Nagar', 'Rabari Colony', 'Jogeshwari Society', 'Purvdeep Society', 'CTM Cross Road', 'Express Highway Junction', 'Jashodanagar Char Rasta', 'Ghodasar', 'Isanpur', 'Mukesh Industries', 'Narol', 'Kashiram Textiles', 'BRTS Workshop', 'Chandola Lake', 'Chhipa Society', 'Danilimda Road', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Vasna']
        },
        '5U':{
            'name':'Vasna TO Hanspura Ring Road',
            'route':['Vasna', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Danilimda Road', 'Chhipa Society', 'Chandola Lake', 'BRTS Workshop', 'Kashiram Textiles', 'Narol', 'Mukesh Industries', 'Isanpur', 'Ghodasar', 'Jashodanagar Char Rasta', 'Express Highway Junction', 'CTM Cross Road', 'Purvdeep Society', 'Jogeshwari Society', 'Rabari Colony', 'Ram Rajya Nagar', 'Rameshwar Park', 'Geeta Gauri Cinema', 'Soni ni Chali', 'Viratnagar', 'Bapu Nagar Approach', 'Lilanagar', 'Thakkar Nagar Approach', 'Hirawadi', 'Vijay Park', 'Krishna nagar', 'Dhanush Dhari Mandir', 'Naroda S. T. Workshop', 'Bethak', 'Naroda Gam', 'Naroda Bazaar', 'Muktidham Naroda', 'Haridarshan Char Rasta', 'Swaminarayan Park', 'G.E.B (Naroda)', 'Sthapatya Eligance', 'Hanspura Gam', 'Hanspura Ring Road']
        },
        '6D':{
            'name':'Naroda S. T. Workshop TO Narol',
            'route':['Naroda S. T. Workshop', 'Dhanush Dhari Mandir', 'Krishna nagar', 'Vijay Park', 'Hirawadi', 'Thakkar Nagar Approach', 'Lilanagar', 'Bapu Nagar Approach', 'Viratnagar', 'Soni ni Chali', 'Geeta Gauri Cinema', 'Rameshwar Park', 'Ram Rajya Nagar', 'Rabari Colony', 'Jogeshwari Society', 'Purvdeep Society', 'CTM Cross Road', 'Express Highway Junction', 'Jashodanagar Char Rasta', 'Ghodasar', 'Isanpur', 'Mukesh Industries', 'Narol']
        },
        '6U':{
            'name':'Narol TO Naroda S. T. Workshop',
            'route':['Narol', 'Mukesh Industries', 'Isanpur', 'Ghodasar', 'Jashodanagar Char Rasta', 'Express Highway Junction', 'CTM Cross Road', 'Purvdeep Society', 'Jogeshwari Society', 'Rabari Colony', 'Ram Rajya Nagar', 'Rameshwar Park', 'Geeta Gauri Cinema', 'Soni ni Chali', 'Viratnagar', 'Bapu Nagar Approach', 'Lilanagar', 'Thakkar Nagar Approach', 'Hirawadi', 'Vijay Park', 'Krishna nagar', 'Dhanush Dhari Mandir', 'Naroda S. T. Workshop']
        },
        '14D':{
            'name':'Naroda Gam TO Sanand Circle',
            'route':['Naroda Gam', 'Bethak', 'Naroda S. T. Workshop', 'Saijpur Towers', 'Municipal North Zone Office', 'Memco Cross Road', 'Naroda Fruit Market', 'Ashok Mill', 'Jeening Press', 'Arvind Mill', 'G.C.S. Hospital', 'Kalupur Ghee Bazar', 'Kalupur', 'Sarangpur Darwaja', 'Karnamukteshwar Mahadev', 'Raipur Darwaja', 'Astodiya Darwaja', 'Geeta Mandir', 'Bhulabhai Park', 'Mangal Park', 'Swaminarayan College', 'Vaikunth Dham Mandir', 'Danilimda Char Rasta', 'Khodiyarnagar', 'Chandranagar', 'Anjali', 'Vasna', 'Pravinnagar', 'Maktampura Ward Office', 'Juhapura Road', 'Khurshid Park', 'Ambar Tower', 'Sarkhej Circle', 'Sanand Circle']
        },
        '14U':{
            'name':'anand Circle TO Naroda Gam',
            'route':['Sanand Circle', 'Sarkhej Circle', 'Ambar Tower', 'Khurshid Park', 'Juhapura Road', 'Maktampura Ward Office', 'Pravinnagar', 'Vasna', 'Anjali', 'Chandranagar', 'Khodiyarnagar', 'Danilimda Char Rasta', 'Vaikunth Dham Mandir', 'Swaminarayan College', 'Mangal Park', 'Bhulabhai Park', 'Geeta Mandir', 'Astodiya Darwaja', 'Raipur Darwaja', 'Karnamukteshwar Mahadev', 'Sarangpur Darwaja', 'Kalupur',  'G.C.S. Hospital', 'Arvind Mill', 'Jeening Press', 'Ashok Mill', 'Naroda Fruit Market', 'Memco Cross Road', 'Municipal North Zone Office', 'Saijpur Towers', 'Naroda S. T. Workshop', 'Bethak', 'Naroda Gam']
        }

    },
   "AMTS": {
    "49/2": [
        {
            "name": "Gujarat University - Nirant Chokdi",
            "route": ["Gujarat University", "Shaifali Society", "Gujarati Friend Society", "Panjrapol", "L Colony", "Nehrunagar Char Rasta","Goverenment Quarters (Nehrunagar)", "Snehkunj", "Exise Chowki (Cn)", "C.N. Vidyalaya", "Panchvati", "Law College", "Sharda Mandir", "Dr.House (Parimal Crossing)", "Nutan Society", "Tolaknagar", "Mahalakshmi Society", "Paldi", "Museum", "Calico Colony", "A.M.T.S. Staff Quarters", "Municipal Chal (S.T.)", "ST Bus Station", "Astodiya Darwaja (BRTS)", "Raipur Darwaja (BRTS)", "Karnmukteshwer Mahadev (BRTS)", "Sarangpur Darwaja", "Sarangpur", "Kamdar Medan", "Hathi Khai", "Bombay Housing Police Line", "Patel Mills", "Masdan Mills", "Ganjifarak Mills", "Rakhiyal Cross Road", "Anant Mills", "Soma Textiles", "Ajit Mills", "Sonini Chali", "Grid Station (C.M.C)", "Quick Metal Industries", "Rabari Vasahat", "Bhikshuk Gruh", "Vallabh Nagar", "Chotalal ni Chali", "Odhav Gam Approach", "Odhav Terminal", "Aagman Park", "Saguna Park", "Gajanand Park", "Rushabhnagar", "Dipalinagar", "Adinathnagar", "Takshshila Habitat", "Jadeshwar Van", "Vastral Depo", "Karnavati Char Rasta", "Karnavti Banglows", "Madhav Park", "Swaminarayan Gurukul", "Maruti Vidhyalay", "Nirant Chokdi"]
        },
        {
            "name": "Nirant Chokdi - Gujarat University",
            "route": ["Nirant Chokdi", "Maruti Vidhyalay", "Swaminarayan Gurukul", "Madhav Park", "Karnavti Banglows", "Karnavati Char Rasta", "Vastral Depo", "Jadeshwar Van", "Takshshila Habitat", "Adinathnagar", "Dipalinagar", "Rushabhnagar", "Gajanand Park", "Saguna Park", "Aagman Park", "Odhav Terminal", "Odhav Gam Approach", "Chotalal ni Chali", "Vallabh Nagar", "Bhikshuk Gruh", "Rabari Vasahat", "Quick Metal Industries", "Grid Station (C.M.C)", "Sonini Chali", "Ajit Mills", "Soma Textiles", "Anant Mills", "Rakhiyal Cross Road", "Ganjifarak Mills", "Masdan Mills", "Patel Mills", "Bombay Housing Police Line", "Hathi Khai", "Kamdar Medan", "Sarangpur", "Sarangpur Darwaja", "Karnmukteshwer Mahadev (BRTS)", "Raipur Darwaja (BRTS)", "Astodiya Darwaja (BRTS)", "ST Bus Station", "Municipal Chal (S.T.)", "A.M.T.S. Staff Quarters", "Calico Colony", "Museum", "Paldi", "Mahalakshmi Society", "Tolaknagar", "Nutan Society", "Dr.House (Parimal Crossing)", "Sharda Mandir", "Law College", "Panchvati", "C.N. Vidyalaya", "Exise Chowki (Cn)", "Snehkunj", "Goverenment Quarters (Nehrunagar)", "Nehrunagar Char Rasta", "L Colony", "Panjrapol", "Gujarati Friend Society", "Shaifali Society", "Gujarat University"]
        }
    ],
    "401": [
        {
            "name": "Vasna - Chandkheda (Sarthi Bunglows)",
            "route": ["Vasna", "Jawaharnagar", "Bhaththa (Vasna)", "Anandnagar", "Fatehnagar", "Jain Merchant Society", "Mahalakshmi Society", "Paldi", "Pritamnagar", "Arvind Sales Emporium", "Congress Bhavan", "V.S. Hospital", "Sanyas Ashram", "Gandhigram Railway Station", "Nataraj Cinema", "Vallabhsadan", "Mill Owners Association", "Mount Carmel School", "Income Tax Office", "Gujarat Vidyapith", "Usmanpura", "Champaner Society", "Vadaj", "Chandrabhaga Bridge", "Gandhi Ashram", "Lal Bangla (Abhay Ghat)", "Collector Office", "Subhash Bridge Circle", "Keshavnagar Taanki", "River Bridge", "Railway Overbridge", "Power House Crossing", "Power House", "Power House Staff Quarters", "Municipal Snanagar (Sabarmati)", "Chintamani Society", "Abu-Koba Cross Road", "Acher Depot", "Lakshminagar", "Motera Road", "O.N.G.C. Office", "Parshwanathnagar", "Shivshakti Nagar (Chandkheda)", "Chandkheda Gam", "Satyamev Hospital", "Chandkheda (Sarthi Bunglows)"]
        },
        {
            "name": "Chandkheda (Sarthi Bunglows) - Vasna",
            "route": ["Chandkheda (Sarthi Bunglows)", "Satyamev Hospital", "Chandkheda Gam", "Shivshakti Nagar (Chandkheda)", "Parshwanathnagar", "O.N.G.C. Office", "Motera Road", "Lakshminagar", "Acher Depot", "Abu-Koba Cross Road", "Chintamani Society", "Municipal Snanagar (Sabarmati)", "Power House Staff Quarters", "Power House", "Power House Crossing", "Railway Overbridge", "River Bridge", "Keshavnagar Taanki", "Subhash Bridge Circle", "Collector Office", "Lal Bangla (Abhay Ghat)", "Gandhi Ashram", "Chandrabhaga Bridge", "Vadaj", "Champaner Society", "Usmanpura", "Gujarat Vidyapith", "Income Tax Office", "Mount Carmel School", "Mill Owners Association", "Vallabhsadan", "Nataraj Cinema", "Gandhigram Railway Station", "Sanyas Ashram", "V.S. Hospital", "Congress Bhavan", "Arvind Sales Emporium", "Pritamnagar", "Paldi", "Mahalakshmi Society", "Jain Merchant Society", "Fatehnagar", "Anandnagar", "Bhaththa (Vasna)", "Jawaharnagar", "Vasna"]
        }
    ],
    "143": [
        {
            "name": "Pasunj Gam - Sarangpur",
            "route": ["Pasunj Gam", "Baliyadev Mandir (Pasunj)", "Madhabhainu Khetar", "Bhagatno Kuvo", "Pasunj Canal", "Galajino Kuvo", "Rambhaino Kuvo", "Harikrushna Farm", "Sarkari Bor", "Seva Sahakari Mandali", "Swaminarayan Society", "Kubadthal Gam", "Harisiddh Matanu Mandir", "Smrutivan", "Talavdi (Lalpur Cross Road)", "Ambe Matanu Mandir", "Zanu Gam", "Khari Nadi Approach", "Nilkanthpura", "Nilkanth Mahadev", "Dasamanu Mandir", "Zanu Patiya", "Madhavanand Ashram Approach", "Bhuvaldi Gam", "Bhuvaldi Para", "Grid Thambhalo", "Grid Transformer", "Hinglajmata Approach", "Gopalnagar", "Chinubhainagar", "Singarwa Patiya", "School", "Kathwada Patiya", "Dwarkanath Hindi Highschool", "Bhagwatinagar", "Nityanand Ashram", "Gujarat Vepari Mahamandal", "S.P. Ring Road (Odhav)", "Girnar Scooter", "Odhav Terminal", "Odhav Gam Approach", "Chotalal ni Chali", "Vallabh Nagar", "Bhikshuk Gruh", "Rabari Vasahat", "Quick Metal Industries", "Grid Station (C.M.C.)", "Sonini Chali", "Ajit Mills", "Soma Textile", "Anant Mills", "Rakhiyal Cross Road", "Ganjifarak Mills", "Masdan Mills", "Patel Mills", "Bombay Housing Police Line", "Hathi Khai", "Kamdar Medan", "Sarangpur"]
        },
        {
            "name": "Sarangpur - Pasunj Gam",
            "route": ["Sarangpur", "Kamdar Medan", "Hathi Khai", "Bombay Housing Police Line", "Patel Mills", "Masdan Mills", "Ganjifarak Mills", "Rakhiyal Cross Road", "Anant Mills", "Soma Textile", "Ajit Mills", "Sonini Chali", "Grid Station (C.M.C.)", "Quick Metal Industries", "Rabari Vasahat", "Bhikshuk Gruh", "Vallabh Nagar", "Chotalal ni Chali", "Odhav Gam Approach", "Odhav Terminal", "Girnar Scooter", "S.P. Ring Road (Odhav)", "Gujarat Vepari Mahamandal", "Nityanand Ashram", "Bhagwatinagar", "Dwarkanath Hindi Highschool", "Kathwada Patiya", "School", "Singarwa Patiya", "Chinubhainagar", "Gopalnagar", "Hinglajmata Approach", "Grid Transformer", "Grid Thambhalo", "Bhuvaldi Para", "Bhuvaldi Gam", "Madhavanand Ashram Approach", "Zanu Patiya", "Dasamanu Mandir", "Nilkanth Mahadev", "Nilkanthpura", "Khari Nadi Approach", "Zanu Gam", "Ambe Matanu Mandir", "Talavdi (Lalpur Cross Road)", "Smrutivan", "Harisiddh Matanu Mandir", "Kubadthal Gam", "Swaminarayan Society", "Seva Sahakari Mandali", "Sarkari Bor", "Harikrushna Farm", "Rambhaino Kuvo", "Galajino Kuvo", "Pasunj Canal", "Bhagatno Kuvo", "Madhabhainu Khetar", "Baliyadev Mandir (Pasunj)", "Pasunj Gam"]
        }
    ],
     "142": [
        {
            "name": "Gujarat University - Vastral Gam",
            "route": ["Gujarat University", "P.W.D. Workshop", "St. Xaviers College", "Rajhans Society", "Municipal Quarters (C.G.Road)", "Lal Bangla (C.G.Road)", "Patel Society", "Panchvati", "Law College", "University Granth Nirman Board", "Hope Neuro Care Hospital", "Gujarat College", "Madalpur", "Town Hall", "Sanyas Ashram", "Gandhigram Railway Station", "Sardarbag", "Lal Darwaja", "Tilakbag", "Khamasa", "Sardar Bhavan", "Astodia Chakla", "Astodiya Darwaja", "Raipur Darwaja", "New Cloth Market", "Sarangpur", "Kamdar Medan", "Hathi Khai", "Bombay Housing Police Line", "Patel Mills", "Shudhhodhan Nagar", "Gomtipur Darwaja", "Neminath Derasar (Gomtipur)", "Bhagyoday Society (Sukhramnagar)", "New Cotton Mills", "Indiranagar", "Amraiwad", "Mahadev Nagar", "Saidham Tenament", "Triveni Park", "Surbhi Society", "Ratanpura", "Pushpak Residency", "Ramol Gam", "Ramol Village", "Vastral Village", "Vastral Gam"]
        },
        {
            "name": "Vastral Gam - Gujarat University",
            "route": ["Vastral Gam", "Vastral Village", "Ramol Village", "Ramol Gam", "Pushpak Residency", "Ratanpura", "Surbhi Society", "Triveni Park", "Saidham Tenament", "Mahadev Nagar", "Amraiwad", "Indiranagar", "New Cotton Mills", "Bhagyoday Society (Sukhramnagar)", "Neminath Derasar (Gomtipur)", "Gomtipur Darwaja", "Shudhhodhan Nagar", "Patel Mills", "Bombay Housing Police Line", "Hathi Khai", "Kamdar Medan", "Sarangpur", "New Cloth Market", "Raipur Darwaja", "Astodiya Darwaja", "Astodia Chakla", "Sardar Bhavan", "Khamasa", "Tilakbag", "Lal Darwaja", "Sardarbag", "Gandhigram Railway Station", "Sanyas Ashram", "Town Hall", "Madalpur", "Gujarat College", "Hope Neuro Care Hospital", "University Granth Nirman Board", "Law College", "Panchvati", "Patel Society", "Lal Bangla (C.G.Road)", "Municipal Quarters (C.G.Road)", "Rajhans Society", "St. Xaviers College", "P.W.D. Workshop", "Gujarat University"]
        }
    ],
    "150": [ 
        {
            "name": "Sarkhej Gam - Chinubhainagar",
            "route": ["Sarkhej Gam", "Sarkhej Railway Station", "Bhavani Tractor", "Sarkhej Bus Stand", "Factory (Sarkhej)", "Amber Tower", "Fatehwadi", "Khurshid Park", "Gandhi Smruti", "Juhapura Road", "Prakash College", "Kamdar Society", "Sarani", "Guptanagar", "Pravin Nagar", "Vasna", "Jawaharnagar", "Bhaththa (Vasna)", "Anandnagar", "Fatehnagar", "Jain Merchant Society", "Mahalakshmi Society", "Paldi", "Museum", "Calico Colony", "A.M.T.S. Staff Quarters", "Municipal Chal (S.T.)", "Jamalpur Depo", "Astodiya Darwaja", "Raipur Darwaja", "Mahipatram Ashram", "New Cloth Market", "New Cloth", "Hirabhai Market", "Vanijay Bhavan", "Aabad Dairy", "Zoo", "Kankariya", "Apral Park", "Sarangpur Mills", "New Cotton Mills", "Sukhram Nagar", "Government Quarters", "Rakhiyal Cross Road", "Anant Mills", "Ajit Mills", "Sonini Chali", "Quick Metal Industries","Rabari Vasahat", "Bhikhshuk Gruh", "Vallabhnagar", "S.P. Ring Road (Odhav)", "Gujarat Vepari Mahamandal", "Nityanand Ashram", "Bhagwatinagar", "Dwarkanath Hindi Highschool", "Kathwada Patiya", "School", "Singarwa Patiya", "Chinubhainagar"]
        },
        {
            "name": "Chinubhainagar - Sarkhej Gam",
            "route": ["Chinubhainagar", "Singrva Patiya", "School", "Kathwada Patiya", "Dwarkanath Hindi Highschool", "Bhagwatinagar", "Nityanand Ashram", "Gujarat Vepari Mahamandal", "S.P. Ring Road (Odhav)", "Vallabhnagar", "Bhikhshuk Gruh","Rabari Vasahat", "Quick Metal Industries", "Sonini Chali", "Ajit Mills", "Anant Mills", "Rakhiyal Cross Road", "Government Quarters", "Sukhram Nagar", "New Cotton Mills", "Sarangpur Mills", "Apral Park", "Kankariya", "Zoo", "Aabad Dairy", "Vanijay Bhavan", "Hirabhai Market", "New Cloth", "New Cloth Market", "Mahipatram Ashram", "Raipur Darwaja", "Astodiya Darwaja", "Jamalpur Depo", "Municipal Chal (S.T.)", "A.M.T.S. Staff Quarters", "Calico Colony", "Museum", "Paldi", "Mahalakshmi Society", "Jain Merchant Society", "Fatehnagar", "Anandnagar", "Bhaththa (Vasna)", "Jawaharnagar", "Vasna", "Pravin Nagar", "Guptanagar", "Sarani", "Kamdar Society", "Prakash College", "Juhapura Road", "Gandhi Smruti", "Khurshid Park", "Fatehwadi", "Amber Tower", "Factory (Sarkhej)", "Sarkhej Bus Stand", "Bhavani Tractor", "Sarkhej Railway Station", "Sarkhej Gam"]
        }
    ]
},
    "METRO": {
        "line1_EW": {
            "name": "East-West Corridor (Vastral Gam to Thaltej)",
            "route": [
                "Vastral Gam","Vastral","Nirant Cross Road","Rabari Colony","Amraiwadi","Apparel Park","Kankaria East","Kalupur Metro Station","Gheekanta","Shahpur","Old High Court","SP Stadium","Commerce Six Road","Gujarat University","Gurukul Road","Doordarshan Kendra","Thaltej"
            ]
        },
        "line1_WE": {
            "name": "East-West Corridor (Thaltej to Vastral Gam)",
            "route": [
                "Thaltej","Doordarshan Kendra","Gurukul Road","Gujarat University","Commerce Six Road","SP Stadium","Old High Court","Shahpur","Gheekanta","Kalupur Metro Station","Kankaria East","Apparel Park","Amraiwadi","Rabari Colony","Nirant Cross Road","Vastral","Vastral Gam"
            ]
        },
        "line2_NS": {
            "name": "North-South Corridor (APMC to Motera Stadium)",
            "route": ["APMC","Jivraj Park","Rajivnagar","Shreyas","Paldi","Gandhigram", "Old High Court","Usmanpura","Vijaynagar","Vadaj","Ranip","Sabarmati Railway Station (under construction)","AEC","Sabarmati","Motera Stadium"
            ]
        },
        "line2_SN": {
            "name": "North-South Corridor (Motera Stadium to APMC)",
            "route": ["Motera Stadium","Sabarmati","AEC","Sabarmati Railway Station (under construction)","Ranip","Vadaj","Vijaynagar","Usmanpura", "Old High Court","Gandhigram","Paldi","Shreyas","Rajivnagar","Jivraj Park","APMC"
            ]
        }
    }
}
    

# Function to create a lowercase copy of the data (without modifying original data)
def to_lowercase_copy(data):
    if isinstance(data, dict):
        return {key: to_lowercase_copy(value) for key, value in data.items()}  # Keep keys as they are
    elif isinstance(data, list):
        return [to_lowercase_copy(item) for item in data]
    elif isinstance(data, str):
        return data.lower()  # Convert only values (stop names) to lowercase
    else:
        return data

# Create a lowercase version of the data for processing
buses_lowercase = to_lowercase_copy(buses)

# Save the original buses data (unchanged)
if __name__ == "__main__":
    with open("buses.json", "w") as file:
        json.dump(buses, file, indent=4)

print("buses.json updated successfully!")
