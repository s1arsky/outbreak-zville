#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Outbreak Zville v0.22 (FINAL) - single-file build.

Simulation of zombie virus outbreak in an isolated village.
Console text & ASCII graphics. Python standard library only -
no dependencies, no data files: this one script is the whole game.

Merged from the original three scripts and the embedded name
lists; runs from any working directory.

BSD 3-Clause License

Copyright (c) 2018, jaggiJ (jagged93 <AT> gmail <DOT> com), Aleksander Zubert
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
"""


import datetime
import logging
import random
import sys
import time
import traceback

# Silence all logging (the original disabled only DEBUG, which still
# leaked INFO lines into the game output).
logging.disable(logging.CRITICAL)



# ---- Embedded name lists (from the original name files) ----
_MALE_RAW = '''
Liam
Noah
William
James
Logan
Benjamin
Mason
Elijah
Oliver
Jacob
Lucas
Michael
Alexander
Ethan
Daniel
Matthew
Aiden
Henry
Joseph
Jackson
Samuel
Sebastian
David
Carter
Wyatt
Jayden
John
Owen
Dylan
Luke
Gabriel
Anthony
Isaac
Grayson
Jack
Julian
Levi
Christopher
Joshua
Andrew
Lincoln
Mateo
Ryan
Jaxon
Nathan
Aaron
Isaiah
Thomas
Charles
Caleb
Josiah
Christian
Hunter
Eli
Jonathan
Connor
Landon
Adrian
Asher
Cameron
Leo
Theodore
Jeremiah
Hudson
Robert
Easton
Nolan
Nicholas
Ezra
Colton
Angel
Brayden
Jordan
Dominic
Austin
Ian
Adam
Elias
Jaxson
Greyson
Jose
Ezekiel
Carson
Evan
Maverick
Bryson
Jace
Cooper
Xavier
Parker
Roman
Jason
Santiago
Chase
Sawyer
Gavin
Leonardo
Kayden
Ayden
Jameson
Kevin
Bentley
Zachary
Everett
Axel
Tyler
Micah
Vincent
Weston
Miles
Wesley
Nathaniel
Harrison
Brandon
Cole
Declan
Luis
Braxton
Damian
Silas
Tristan
Ryder
Bennett
George
Emmett
Justin
Kai
Max
Diego
Luca
Ryker
Carlos
Maxwell
Kingston
Ivan
Maddox
Juan
Ashton
Jayce
Rowan
Kaiden
Giovanni
Eric
Jesus
Calvin
Abel
King
Camden
Amir
Blake
Alex
Brody
Malachi
Emmanuel
Jonah
Beau
Jude
Antonio
Alan
Elliott
Elliot
Waylon
Xander
Timothy
Victor
Bryce
Finn
Brantley
Edward
Abraham
Patrick
Grant
Karter
Hayden
Richard
Miguel
Joel
Gael
Tucker
Rhett
Avery
Steven
Graham
Kaleb
Jasper
Jesse
Matteo
Dean
Zayden
Preston
August
Oscar
Jeremy
Alejandro
Marcus
Dawson
Lorenzo
Messiah
Zion
Maximus
River
Zane
Mark
Brooks
Nicolas
Paxton
Judah
Emiliano
Kaden
Bryan
Kyle
Myles
Peter
Charlie
Kyrie
Thiago
Brian
Kenneth
Andres
Lukas
Aidan
Jax
Caden
Milo
Paul
Beckett
Brady
Colin
Omar
Bradley
Javier
Knox
Jaden
Barrett
Israel
Matias
Jorge
Zander
Derek
Josue
Cayden
Holden
Griffin
Arthur
Leon
Felix
Remington
Jake
Killian
Clayton
Sean
Adriel
Riley
Archer
Legend
Erick
Enzo
Corbin
Francisco
Dallas
Emilio
Gunner
Simon
Andre
Walter
Damien
Chance
Phoenix
Colt
Tanner
Stephen
Kameron
Tobias
Manuel
Amari
Emerson
Louis
Cody
Finley
Iker
Martin
Rafael
Nash
Beckham
Cash
Karson
Rylan
Reid
Theo
Ace
Eduardo
Spencer
Raymond
Maximiliano
Anderson
Ronan
Lane
Cristian
Titus
Travis
Jett
Ricardo
Bodhi
Gideon
Jaiden
Fernando
Mario
Conor
Keegan
Ali
Cesar
Ellis
Jayceon
Walker
Cohen
Arlo
Hector
Dante
Kyler
Garrett
Donovan
Seth
Jeffrey
Tyson
Jase
Desmond
Caiden
Gage
Atlas
Major
Devin
Edwin
Angelo
Orion
Conner
Julius
Marco
Jensen
Daxton
Peyton
Zayn
Collin
Jaylen
Dakota
Prince
Johnny
Kayson
Cruz
Hendrix
Atticus
Troy
Kane
Edgar
Sergio
Kash
Marshall
Johnathan
Romeo
Shane
Warren
Joaquin
Wade
Leonel
Trevor
Dominick
Muhammad
Erik
Odin
Quinn
Jaxton
Dalton
Nehemiah
Frank
Grady
Gregory
Andy
Solomon
Malik
Rory
Clark
Reed
Harvey
Zayne
Jay
Jared
Noel
Shawn
Fabian
Ibrahim
Adonis
Ismael
Pedro
Leland
Malakai
Malcolm
Alexis
Kason
Porter
Sullivan
Raiden
Allen
Ari
Russell
Princeton
Winston
Kendrick
Roberto
Lennox
Hayes
Finnegan
Nasir
Kade
Nico
Emanuel
Landen
Moises
Ruben
Hugo
Abram
Adan
Khalil
Zaiden
Augustus
Marcos
Philip
Phillip
Cyrus
Esteban
Braylen
Albert
Bruce
Kamden
Lawson
Jamison
Sterling
Damon
Gunnar
Kyson
Luka
Franklin
Ezequiel
Pablo
Derrick
Zachariah
Cade
Jonas
Dexter
Kolton
Remy
Hank
Tate
Trenton
Kian
Drew
Mohamed
Dax
Rocco
Bowen
Mathias
Ronald
Francis
Matthias
Milan
Maximilian
Royce
Skyler
Corey
Kasen
Drake
Gerardo
Jayson
Sage
Braylon
Benson
Moses
Alijah
Rhys
Otto
Oakley
Armando
Jaime
Nixon
Saul
Scott
Brycen
Ariel
Enrique
Donald
Chandler
Asa
Eden
Davis
Keith
Frederick
Rowen
Lawrence
Leonidas
Aden
Julio
Darius
Johan
Deacon
Cason
Danny
Nikolai
Taylor
Alec
Royal
Armani
Kieran
Luciano
Omari
Rodrigo
Arjun
Ahmed
Brendan
Cullen
Raul
Raphael
Ronin
Brock
Pierce
Alonzo
Casey
Dillon
Uriel
Dustin
Gianni
Roland
Landyn
Kobe
Dorian
Emmitt
Ryland
Apollo
Aarav
Roy
Duke
Quentin
Sam
Lewis
Tony
Uriah
Dennis
Moshe
Isaias
Braden
Quinton
Cannon
Ayaan
Mathew
Kellan
Niko
Edison
Izaiah
Jerry
Gustavo
Jamari
Marvin
Mauricio
Ahmad
Mohammad
Justice
Trey
Elian
Mohammed
Sincere
Yusuf
Arturo
Callen
Rayan
Keaton
Wilder
Mekhi
Memphis
Cayson
Conrad
Kaison
Kyree
Soren
Colby
Bryant
Lucian
Alfredo
Cassius
Marcelo
Nikolas
Brennan
Darren
Jasiah
Jimmy
Lionel
Reece
Ty
Chris
Forrest
Korbin
Tatum
Jalen
Santino
Case
Leonard
Alvin
Issac
Bo
Quincy
Mack
Samson
Rex
Alberto
Callum
Curtis
Hezekiah
Finnley
Briggs
Kamari
Zeke
Raylan
Neil
Titan
Julien
Kellen
Devon
Kylan
Roger
Axton
Carl
Douglas
Larry
Crosby
Fletcher
Makai
Nelson
Hamza
Lance
Alden
Gary
Wilson
Alessandro
Ares
Kashton
Bruno
Jakob
Stetson
Zain
Cairo
Nathanael
Byron
Harry
Harley
Mitchell
Maurice
Orlando
Kingsley
Kaysen
Sylas
Trent
Ramon
Boston
Lucca
Noe
Jagger
Reyansh
Vihaan
Randy
Thaddeus
Lennon
Kannon
Kohen
Tristen
Valentino
Maxton
Salvador
Abdiel
Langston
Rohan
Kristopher
Yosef
Rayden
Lee
Callan
Tripp
Deandre
Joe
Morgan
Dariel
Colten
Reese
Jedidiah
Ricky
Bronson
Terry
Eddie
Jefferson
Lachlan
Layne
Clay
Madden
Jamir
Tomas
Kareem
Stanley
Brayan
Amos
Kase
Kristian
Clyde
Ernesto
Tommy
Casen
Ford
Crew
Braydon
Brecken
Hassan
Axl
Boone
Leandro
Samir
Jaziel
Magnus
Abdullah
Yousef
Branson
Jadiel
Jaxen
Layton
Franco
Ben
Grey
Kelvin
Chaim
Demetrius
Blaine
Ridge
Colson
Melvin
Anakin
Aryan
Lochlan
Jon
Canaan
Dash
Zechariah
Alonso
Otis
Zaire
Marcel
Brett
Stefan
Aldo
Jeffery
Baylor
Talon
Dominik
Flynn
Carmelo
Dane
Jamal
Kole
Enoch
Graysen
Kye
Vicente
Fisher
Ray
Fox
Jamie
Rey
Zaid
Allan
Emery
Gannon
Joziah
Rodney
Juelz
Sonny
Terrance
Zyaire
Augustine
Cory
Felipe
Aron
Jacoby
Harlan
Marc
Bobby
Joey
Anson
Huxley
Marlon
Anders
Guillermo
Payton
Castiel
Damari
Shepherd
Azariah
Harold
Harper
Henrik
Houston
Kairo
Willie
Elisha
Ameer
Emory
Skylar
Sutton
Alfonso
Brentley
Toby
Blaze
Eugene
Shiloh
Wayne
Darian
Gordon
London
Bodie
Jordy
Jermaine
Denver
Gerald
Merrick
Musa
Vincenzo
Kody
Yahir
Brodie
Trace
Darwin
Tadeo
Bentlee
Billy
Hugh
Reginald
Vance
Westin
Cain
Arian
Dayton
Javion
Terrence
Brysen
Jaxxon
Thatcher
Landry
Rene
Westley
Miller
Alvaro
Cristiano
Eliseo
Ephraim
Adrien
Jerome
Khalid
Aydin
Mayson
Alfred
Duncan
Junior
Kendall
Zavier
Koda
Maison
Caspian
Maxim
Kace
Zackary
Rudy
Coleman
Keagan
Kolten
Maximo
Dario
Davion
Kalel
Briar
Jairo
Misael
Rogelio
Terrell
Heath
Micheal
Wesson
Aaden
Brixton
Draven
Xzavier
Darrell
Keanu
Ronnie
Konnor
Will
Dangelo
Frankie
Kamryn
Salvatore
Santana
Shaun
Coen
Leighton
Mustafa
Reuben
Ayan
Blaise
Dimitri
Keenan
Van
Achilles
Channing
Ishaan
Wells
Benton
Lamar
Nova
Yahya
Dilan
Gibson
Camdyn
Ulises
Alexzander
Valentin
Shepard
Alistair
Eason
Kaiser
Leroy
Zayd
Camilo
Markus
Foster
Davian
Dwayne
Jabari
Judson
Koa
Yehuda
Lyric
Tristian
Agustin
Bridger
Vivaan
Brayson
Emmet
Marley
Mike
Nickolas
Kenny
Leif
Bjorn
Ignacio
Rocky
Chad
Gatlin
Greysen
Kyng
Randall
Reign
Vaughn
Jessie
Louie
Shmuel
Zahir
Ernest
Javon
Khari
Reagan
Avi
Ira
Ledger
Simeon
Yadiel
Maddux
Seamus
Jad
Jeremias
Kylen
Rashad
Santos
Cedric
Craig
Dominique
Gianluca
Jovanni
Bishop
Brenden
Anton
Camron
Giancarlo
Lyle
Alaric
Decker
Eliezer
Ramiro
Yisroel
Howard
Jaxx
'''
_FEMALE_RAW = '''
Emma
Olivia
Ava
Isabella
Sophia
Mia
Charlotte
Amelia
Evelyn
Abigail
Harper
Emily
Elizabeth
Avery
Sofia
Ella
Madison
Scarlett
Victoria
Aria
Grace
Chloe
Camila
Penelope
Riley
Layla
Lillian
Nora
Zoey
Mila
Aubrey
Hannah
Lily
Addison
Eleanor
Natalie
Luna
Savannah
Brooklyn
Leah
Zoe
Stella
Hazel
Ellie
Paisley
Audrey
Skylar
Violet
Claire
Bella
Aurora
Lucy
Anna
Samantha
Caroline
Genesis
Aaliyah
Kennedy
Kinsley
Allison
Maya
Sarah
Madelyn
Adeline
Alexa
Ariana
Elena
Gabriella
Naomi
Alice
Sadie
Hailey
Eva
Emilia
Autumn
Quinn
Nevaeh
Piper
Ruby
Serenity
Willow
Everly
Cora
Kaylee
Lydia
Aubree
Arianna
Eliana
Peyton
Melanie
Gianna
Isabelle
Julia
Valentina
Nova
Clara
Vivian
Reagan
Mackenzie
Madeline
Brielle
Delilah
Isla
Rylee
Katherine
Sophie
Josephine
Ivy
Liliana
Jade
Maria
Taylor
Hadley
Kylie
Emery
Adalynn
Natalia
Annabelle
Faith
Alexandra
Ximena
Ashley
Brianna
Raelynn
Bailey
Mary
Athena
Andrea
Leilani
Jasmine
Lyla
Margaret
Alyssa
Adalyn
Arya
Norah
Khloe
Kayla
Eden
Eliza
Rose
Ariel
Melody
Alexis
Isabel
Sydney
Juliana
Lauren
Iris
Emerson
London
Morgan
Lilly
Charlie
Aliyah
Valeria
Arabella
Sara
Finley
Trinity
Ryleigh
Jordyn
Jocelyn
Kimberly
Esther
Molly
Valerie
Cecilia
Anastasia
Daisy
Reese
Laila
Mya
Amy
Teagan
Amaya
Elise
Harmony
Paige
Adaline
Fiona
Alaina
Nicole
Genevieve
Lucia
Alina
Mckenzie
Callie
Payton
Eloise
Brooke
Londyn
Mariah
Julianna
Rachel
Daniela
Gracie
Catherine
Angelina
Presley
Josie
Harley
Adelyn
Vanessa
Makayla
Parker
Juliette
Amara
Marley
Lila
Ana
Rowan
Alana
Michelle
Malia
Rebecca
Brooklynn
Brynlee
Summer
Sloane
Leila
Sienna
Adriana
Sawyer
Kendall
Juliet
Destiny
Alayna
Elliana
Diana
Hayden
Ayla
Dakota
Angela
Noelle
Rosalie
Joanna
Jayla
Alivia
Lola
Emersyn
Georgia
Selena
June
Daleyza
Tessa
Maggie
Jessica
Remi
Delaney
Camille
Vivienne
Hope
Mckenna
Gemma
Olive
Alexandria
Blakely
Izabella
Catalina
Raegan
Journee
Gabrielle
Lucille
Ruth
Amiyah
Evangeline
Blake
Thea
Amina
Giselle
Lilah
Melissa
River
Kate
Adelaide
Charlee
Vera
Leia
Gabriela
Zara
Jane
Journey
Elaina
Miriam
Briella
Stephanie
Cali
Ember
Lilliana
Aniyah
Logan
Kamila
Brynn
Ariella
Makenzie
Annie
Mariana
Kali
Haven
Elsie
Nyla
Paris
Lena
Freya
Adelynn
Lyric
Camilla
Sage
Jennifer
Paislee
Talia
Alessandra
Juniper
Fatima
Raelyn
Amira
Arielle
Phoebe
Kinley
Ada
Nina
Ariah
Samara
Myla
Brinley
Cassidy
Maci
Aspen
Allie
Keira
Kaia
Makenna
Amanda
Heaven
Joy
Lia
Madilyn
Gracelyn
Laura
Evelynn
Lexi
Haley
Miranda
Kaitlyn
Daniella
Felicity
Jacqueline
Evie
Angel
Danielle
Ainsley
Dylan
Kiara
Millie
Jordan
Maddison
Rylie
Alicia
Maeve
Margot
Kylee
Phoenix
Heidi
Zuri
Alondra
Lana
Madeleine
Gracelynn
Kenzie
Miracle
Shelby
Elle
Adrianna
Bianca
Addilyn
Kira
Veronica
Gwendolyn
Esmeralda
Chelsea
Alison
Skyler
Magnolia
Daphne
Jenna
Everleigh
Kyla
Braelynn
Harlow
Annalise
Mikayla
Dahlia
Maliyah
Averie
Scarlet
Kayleigh
Luciana
Kelsey
Nadia
Amber
Gia
Kamryn
Yaretzi
Carmen
Jimena
Erin
Christina
Katie
Ryan
Viviana
Alexia
Anaya
Serena
Katelyn
Ophelia
Regina
Helen
Remington
Camryn
Cadence
Royalty
Amari
Kathryn
Skye
Emely
Jada
Ariyah
Aylin
Saylor
Kendra
Cheyenne
Fernanda
Sabrina
Francesca
Eve
Mckinley
Frances
Sarai
Carolina
Kennedi
Nylah
Tatum
Alani
Lennon
Raven
Zariah
Leslie
Winter
Abby
Mabel
Sierra
April
Willa
Carly
Jolene
Rosemary
Aviana
Madelynn
Selah
Renata
Lorelei
Briana
Celeste
Wren
Charleigh
Leighton
Annabella
Jayleen
Braelyn
Ashlyn
Jazlyn
Mira
Oakley
Malaysia
Edith
Avianna
Maryam
Emmalyn
Hattie
Kensley
Macie
Bristol
Marlee
Demi
Cataleya
Maia
Sylvia
Itzel
Allyson
Lilith
Melany
Kaydence
Holly
Nayeli
Meredith
Nia
Liana
Megan
Justice
Bethany
Alejandra
Janelle
Elisa
Adelina
Ashlynn
Elianna
Aleah
Myra
Lainey
Blair
Kassidy
Charley
Virginia
Kara
Helena
Sasha
Julie
Michaela
Carter
Matilda
Kehlani
Henley
Maisie
Hallie
Jazmin
Priscilla
Marilyn
Cecelia
Danna
Colette
Baylee
Elliott
Ivanna
Cameron
Celine
Alayah
Hanna
Imani
Angelica
Emelia
Kalani
Alanna
Lorelai
Macy
Karina
Addyson
Aleena
Aisha
Johanna
Mallory
Leona
Mariam
Kynlee
Madilynn
Karen
Karla
Skyla
Beatrice
Dayana
Gloria
Milani
Savanna
Karsyn
Rory
Giuliana
Lauryn
Liberty
Galilea
Aubrie
Charli
Kyleigh
Brylee
Jillian
Anne
Haylee
Dallas
Azalea
Jayda
Tiffany
Avah
Shiloh
Bailee
Jazmine
Esme
Coraline
Madisyn
Elaine
Lilian
Kyra
Kaliyah
Kora
Octavia
Irene
Kelly
Lacey
Laurel
Adley
Anika
Janiyah
Bellissima
Dorothy
Sutton
Julieta
Kimber
Remy
Cassandra
Rebekah
Collins
Elliot
Emmy
Sloan
Hayley
Amalia
Jemma
Jamie
Melina
Leyla
Jaylah
Anahi
Jaliyah
Kailani
Harlee
Wynter
Saige
Alessia
Monica
Anya
Antonella
Emberly
Khaleesi
Ivory
Greta
Maren
Alena
Emory
Alaia
Cynthia
Addisyn
Alia
Lylah
Angie
Ariya
Alma
Crystal
Jayde
Aileen
Kinslee
Siena
Zelda
Katalina
Marie
Pearl
Reyna
Mae
Zahra
Kailey
Jessie
Tiana
Amirah
Madalyn
Alaya
Lilyana
Julissa
Armani
Lennox
Lillie
Jolie
Laney
Roselyn
Mara
Joelle
Rosa
Kaylani
Bridget
Liv
Oaklyn
Aurelia
Clarissa
Elyse
Marissa
Monroe
Kori
Elsa
Rosie
Amelie
Aitana
Aliza
Eileen
Poppy
Emmie
Braylee
Milana
Addilynn
Royal
Chaya
Frida
Bonnie
Amora
Stevie
Tatiana
Malaya
Mina
Emerie
Reign
Zaylee
Annika
Kenia
Linda
Kenna
Faye
Reina
Brittany
Marina
Astrid
Kadence
Mikaela
Jaelyn
Briar
Kaylie
Teresa
Bria
Hadassah
Lilianna
Guadalupe
Rayna
Chanel
Lyra
Noa
Zariyah
Laylah
Aubrielle
Aniya
Livia
Ellen
Meadow
Amiya
Ellis
Elora
Milan
Hunter
Princess
Leanna
Nathalie
Clementine
Nola
Tenley
Simone
Lina
Marianna
Martha
Sariah
Louisa
Noemi
Emmeline
Kenley
Belen
Erika
Myah
Lara
Amani
Ansley
Everlee
Maleah
Salma
Jaelynn
Kiera
Dulce
Nala
Natasha
Averi
Mercy
Penny
Ariadne
Deborah
Elisabeth
Zaria
Hana
Kairi
Yareli
Raina
Ryann
Lexie
Thalia
Karter
Annabel
Christine
Estella
Keyla
Adele
Aya
Estelle
Landry
Tori
Perla
Lailah
Miah
Rylan
Angelique
Avalynn
Romina
Ari
Jaycee
Jaylene
Kai
Louise
Mavis
Scarlette
Belle
Lea
Nalani
Rivka
Ayleen
Calliope
Dalary
Zaniyah
Kaelyn
Sky
Jewel
Joselyn
Madalynn
Paola
Giovanna
Isabela
Karlee
Aubriella
Azariah
Tinley
Dream
Claudia
Corinne
Erica
Milena
Aliana
Kallie
Alyson
Joyce
Tinsley
Whitney
Emilee
Paisleigh
Carolyn
Jaylee
Zoie
Frankie
Andi
Judith
Paula
Xiomara
Aiyana
Amia
Analia
Audrina
Hadlee
Rayne
Amayah
Cara
Celia
Lyanna
Opal
Amaris
Clare
Gwen
Giana
Veda
Alisha
Davina
Rhea
Sariyah
Noor
Danica
Kathleen
Lillianna
Lindsey
Maxine
Paulina
Hailee
Harleigh
Nancy
Jessa
Raquel
Raylee
Zainab
Chana
Lisa
Heavenly
Oaklynn
Aminah
Emmalynn
Patricia
India
Janessa
Paloma
Ramona
Sandra
Abril
Emmaline
Itzayana
Kassandra
Vienna
Marleigh
Kailyn
Novalee
Rosalyn
Hadleigh
Luella
Taliyah
Avalyn
Barbara
Iliana
Jana
Meilani
Aadhya
Alannah
Blaire
Brenda
Casey
Selene
Lizbeth
Adrienne
Annalee
Malani
Aliya
Miley
Nataly
Bexley
Joslyn
Maliah
Zion
Breanna
Melania
Estrella
Ingrid
Jayden
Kaya
Kaylin
Harmoni
Arely
Jazlynn
Kiana
Dana
Mylah
Oaklee
Ailani
Kailee
Legacy
Marjorie
Paityn
Courtney
Ellianna
Jurnee
Karlie
Evalyn
Holland
Kenya
Magdalena
Carla
Halle
Aryanna
Kaiya
Kimora
Naya
Saoirse
Susan
Desiree
Ensley
Renee
Esperanza
Treasure
Caylee
Ellison
Kristina
Adilynn
Anabelle
Egypt
Spencer
Tegan
Aranza
Vada
Emerald
Florence
Marlowe
Micah
Sonia
Sunny
Tara
Riya
Yara
Alisa
Nathalia
Yamileth
Saanvi
Samira
Sylvie
Brenna
Carlee
Jenny
Miya
Monserrat
Zendaya
Alora
'''
_VILLAGE_RAW = '''
Accrington
Acle
Alcester
Aldeburgh
Aldershot
Alfreton
Alnwick
Alsager
Altrincham
Amble
Ambleside
Amersham
Amesbury
Ampthill
Arlesey
Arundel
Ashby Woulds
Ashington
Askern
Aspatria
Atherstone
Attleborough
Axbridge
Axminster
Aylesbury
Aylsham
Bacup
Bakewell
Banbury
Barnard Castle
Chipping Barnet
Barnoldswick
Barnsley
Barnstaple
Basingstoke
Batley
Bawtry
Beaconsfield
Beaminster
Bebington
Beccles
Beckenham
Bedale
Bedford
Bedworth
Belper
Berkhamsted
Beverley
Bewdley
Bexley
Bicester
Biddulph
Bideford
Biggleswade
Billericay
Billingham
Bilston
Bingley
Birchwood
Birkenhead
Bishop Auckland
Blackburn
Blackpool
Blackrod
Blandford Forum
Bodmin
Bognor Regis
Bollington
Bolsover
Bolton
Bootle
Bordon
Boroughbridge
Bournemouth
Bovey Tracey
Brackley
Brading
Bradley Stoke
Bradninch
Braunstone Town
Brentford
Bridgnorth
Bridgwater
Bridlington
Bridport
Brierley
Brigg
Brighouse
Brightlingsea
Brixham
Bromborough
Bromley
Bromsgrove
Bromyard
Broseley
Bruton
Buckfastleigh
Buckingham
Budleigh Salterton
Bulwell
Buntingford
Burford
Burgess Hill
Burnley
Burntwood
Burslem
Burton Latimer
Bushey
Buxton
Caistor
Calne
Camborne
Camelford
Cannock
Canvey Island
Carnforth
Carlton Colville
Carshalton
Castle Cary
Castleford
Chagford
Charlbury
Chatteris
Cheltenham
Chertsey
Chesham
Cheshunt
Chesterfield
Chickerell
Chingford
Chippenham
Chipping Campden
Chipping Sodbury
Chorley
Chorleywood
Chudleigh
Chulmleigh
Church Stretton
Cinderford
Cirencester
Clay Cross
Cleator Moor
Cleckheaton
Cleethorpes
Cleobury Mortimer
Clevedon
Clitheroe
Clun
Coalville
Cockermouth
Coggeshall
Colchester
Colne
Congleton
Conisbrough
Corbridge
Corby
Corsham
Cotgrave
Cowes
Coulsdon
Cramlington
Craven Arms
Crawley
Crediton
Crewe
Crewkerne
Cricklade
Cromer
Crowborough
Croydon
Crowland
Cullompton
Dagenham
Darley Dale
Darlington
Dartford
Darwen
Daventry
Dawley
Dawlish
Denholme
Dereham
Desborough
Devizes
Dewsbury
Didcot
Diss
Doncaster
Dorking
Dover
Dovercourt
Downham Market
Driffield
Droitwich Spa
Dronfield
Dudley
Dukinfield
Dulverton
Dunstable
Dunwich
Dursley
Ealing
Earby
Earl Shilton
Earley
Easingwold
East Cowes
East Grinstead
East Ham
Eastbourne
Eastleigh
Retford
Eccleshall
Edgware
Elland
Ellesmere Port
Emsworth
Enfield Town
Erith
Evesham
Exmouth
Fairford
Fakenham
Fareham
Faringdon
Farnham
Faversham
Fazeley
Featherstone
Felixstowe
Ferndown
Ferryhill
Filey
Filton
Finchley
Fleetwood
Flitwick
Folkestone
Fordbridge
Fordingbridge
Fordwich
Fowey
Framlingham
Frodsham
Frome
Garstang
Gateshead
Glastonbury
Glossop
Godalming
Godmanchester
Goole
Gorleston
Gosport
Grantham
Grassington
Grays
Great Dunmow
Great Torrington
Great Yarmouth
Greater Willington
Grimsby
Guildford
Guisborough
Hailsham
Halesowen
Halesworth
Halewood
Halstead
Haltwhistle
Harlow
Harpenden
Harrogate
Hartlepool
Harwich
Haslemere
Haslingden
Hastings
Hatherleigh
Havant
Hawkinge
Haxby
Hawes
Hayle
Haywards Heath
Hebden Royd
Hedge End
Hednesford
Hedon
Helmsley
Helston
Hemel Hempstead
Hemsworth
Hendon
Hertford
Hessle
Hexham
Higham Ferrers
Highworth
High Wycombe
Hinckley
Hitchin
Hoddesdon
Holbeach
Honiton
Horley
Hornsea
Hornsey
Horsforth
Horsham
Horwich
Houghton Regis
Hounslow
Howden
Huddersfield
Hungerford
Hunstanton
Huntingdon
Ilford
Ilfracombe
Ilkeston
Ilkley
Ilminster
Immingham
Ingleby Barwick
Ipswich
Irthlingborough
Ivybridge
Jarrow
Keighley
Kempston
Kendal
Kenilworth
Kesgrave
Kettering
Keynsham
Kidderminster
Kidsgrove
Kingsbridge
Kingsteignton
Kirkby Lonsdale
Kirkby Stephen
Kirkbymoorside
Knaresborough
Knutsford
Langport
Leatherhead
Lechlade
Ledbury
Leiston
Leominster
Lewes
Leyburn
Leyton
Liskeard
Littlehampton
Longridge
Looe
Lostwithiel
Loughborough
Loughton
Lowestoft
Ludlow
Luton
Lutterworth
Lydd
Lydney
Lyme Regis
Lymington
Lynton
Macclesfield
Maghull
Maidenhead
Maidstone
Manningtree
Mansfield
Marazion
Margate
Market Bosworth
Market Deeping
Market Drayton
Market Harborough
Market Rasen
Market Weighton
Maryport
Masham
Melksham
Meltham
Melton Mowbray
Mexborough
Middleham
Middlesbrough
Middlewich
Midhurst
Midsomer Norton
Millom
Minchinhampton
Minehead
Mirfield
Mitcham
Mitcheldean
Modbury
Morecambe
Moretonhampstead
Mossley
Much Wenlock
Nailsea
Nailsworth
Nantwich
Needham Market
Neston
New Alresford
New Mills
New Milton
New Romney
Newent
Newlyn
Newport Pagnell
Newquay
Newton Abbot
Newton Aycliffe
North Hykeham
North Petherton
North Tawton
North Walsham
Northallerton
Northampton
Northfleet
Northwich
Nuneaton
Oakengates
Oakham
Okehampton
Oldham
Chipping Ongar
Ormskirk
Ossett
Oswestry
Otley
Oundle
Paddock Wood
Padiham
Padstow
Paignton
Painswick
Patchway
Pateley Bridge
Peacehaven
Penistone
Penkridge
Penwortham
Penzance
Pershore
Peterlee
Petersfield
Petworth
Plympton
Pocklington
Polegate
Pontefract
Ponteland
Poole
Porthleven
Potton
Preesall
Prescot
Princes Risborough
Prudhoe
Pudsey
Quedgeley
Queenborough
Radstock
Ramsgate
Raunds
Rawtenstall
Redcar
Redruth
Reigate
Ringwood
Rochdale
Rochford
Romford
Romsey
Rothbury
Rotherham
Rowley Regis
Rugeley
Rushden
Ryde
Saffron Walden
St Austell
St Blazey
St Mawes
St Neots
Salcombe
Saltash
Sandbach
Sandiacre
Sandown
Sawbridgeworth
Saxmundham
Scunthorpe
Seaham
Sedbergh
Sedgefield
Selby
Selsey
Sevenoaks
Shaftesbury
Shanklin
Shepshed
Shepton Mallet
Sherborne
Sheringham
Shifnal
Shildon
Shirebrook
Shrewsbury
Sidmouth
Silloth
Silsden
Sittingbourne
Skegness
Skelmersdale
Skipton
Sleaford
Slough
Smethwick
Snodland
Soham
Solihull
South Brent
South Cave
South Elmsall
South Molton
South Shields
Southam
Southall
Southminster
Southport
Southsea
Southwold
Spennymoor
Spilsby
Sprowston
Stafford
Stalbridge
Stalham
Stalybridge
Stevenage
Steyning
Stockport
Stocksbridge
Stony Stratford
Stotfold
Stourbridge
Stowmarket
Stretford
Strood
Sturminster Newton
Surbiton
Sutton Coldfield
Swaffham
Swanage
Swanley
Swindon
Syston
Tadcaster
Tadley
Taunton
Teignmouth
Telscombe
Tenbury Wells
Tenterden
Tetbury
Tewkesbury
Thame
Thatcham
Thaxted
Thetford
Thirsk
Thrapston
Tickhill
Tidworth
Tipton
Todmorden
Tonbridge
Torpoint
Torquay
Totnes
Tottenham
Tow Law
Towcester
Tring
Trowbridge
Twickenham
Tynemouth
Uckfield
Ulverston
Uppingham
Uttoxeter
Uxbridge
Ventnor
Verwood
Wadebridge
Wadhurst
Wallasey
Wallsend
Walsall
Waltham Cross
Walthamstow
Wantage
Warminster
Warrington
Warwick
Watchet
Watford
Wellingborough
Wednesbury
Wem
Wembley
Wendover
West Bedlington
West Bromwich
West Ham
West Malling
West Mersea
West Tilbury
Westerham
Westhoughton
Wetherby
Weybridge
Whaley Bridge
Whitby
Whitehaven
Whitnash
Whittlesey
Wickwar
Widnes
Wigan
Wigton
Willenhall
Willesden
Wilmslow
Wimborne Minster
Wincanton
Winchcombe
Winchelsea
Winsford
Wirksworth
Wisbech
Witham
Withernsea
Witney
Wiveliscombe
Wivenhoe
Woburn Sands
Woking
Wokingham
Wolsingham
Wood Green
Wooler
Workington
Worksop
Worthing
Wragby
Wymondham
Yarm
Yate
Yateley
Yeovil
'''

MALE_NAMES = [n.strip() for n in _MALE_RAW.split(chr(10)) if n.strip()]
FEMALE_NAMES = [n.strip() for n in _FEMALE_RAW.split(chr(10)) if n.strip()]
VILLAGE_NAMES = [n.strip() for n in _VILLAGE_RAW.split(chr(10)) if n.strip()]

LOCATIONS = ('walking in a park', 'packing stuff into a car\'s trunk',
             'watching a big TV in a saloon', 'playing a game of cards',
             'quarreling passionately')

STORY = """How shit hit the fun?
An isolated village. 
Great place for testing stuff on human subjects, isn't it?    
Concerns about value of human life, dignity and work ethics since long had 
their own spin-off. 
Something happened, let's call it ... 
Lack of transparency for government spending. 
A viral sample has been released.     
Somewhere in the village, patient zero has been exposed to a sample.  
"""

def draw_grid_data(grid_data):
    """
    Prints grid data.
    :param grid_data: list of lists that are grid
    :return: None
    """
    for y in range(len(grid_data)):  # grid has amount of lists equal to len(grid_data)

        for x in range(len(grid_data[y])):  # each list has values amount len(grid_data[x_list])

            print(' ', end='')  # ads extra space between character in same row to match visuals with default big spaces between columns
            cell = grid_data[y][x]

            if x == len(grid_data[y]) - 1:  # last cell printed with default newline \n
                print(cell)

            else:
                print(cell, end='')


def family_fight(family_cache, familyChar, familyStats, sim_speed, population, zombies):
    """
    family members are not included in population
    family_fight() triggers after fight() when family_coord is in infected cell and family is still alive (family_custom != 'dead')
    family home will be reflected on grid only visually, it will serve as trigger and no other functionality on main grid
    outcome of family fight will affect zombies amount and pulped amount
    if family survives (returns family_custom == 'continue'), they will fight next round with new wave
    :param family_cache: integer, amount of zombies that attacked single cell in previous general fight
                                  used as amount of zombies that will attack the family
    :param familyChar: [Anna, Mark, Tina...]
    :param familyStats: list of lists of integers that are family members personal statistics [(3,3,3,6), (3,3,3,6), ...]
    :param sim_speed: int e.g. 2
    :param population: int 200-2500; needed to check if release of all zombies left is needed when pop=0
    :param zombies: int e.g. 15
    :return: family_custom, familyChar, familyStats, zombiesPulped
    """
    if family_cache > zombies or population < 1:  # no more zombies can attack the family than total zombies
        family_cache = zombies                    # if no population left all zombies attack

    print('=' * 78)
    print('The Family has been attacked by {family_cache} zombies.'
          .format(family_cache=family_cache))
    print('{familyChar} prepare to defend perimeter.'.format(familyChar=familyChar))
    print('=' * 78)

    time.sleep(2) if sim_speed == 2 else time.sleep(0)  # delay at end of each fighting round

    roundNumber = 1  # starting round counter value
    zombiesPulped = 0  # tracks how many zombies family pulped to remove them from global later
    family_casualties = []

    # ADVERSARIES GENERATION. Their numbers and stats are generated each simulation.
    adversaryNumber = family_cache

    # lists of zombie characters and zombie stats of those characters
    zombieChar = ['zombie' + str(i + 1) for i in range(adversaryNumber)]
    zombieStats = []  # stats of all zombies in game instance: physical mental health morale

    for i in range(len(zombieChar)):  # appends stats for all number of zombies user defined
        zombieStats.append([3, 2, 6, 3])

    # COMBAT LOOP
    while familyChar != [] and zombieChar != []:  # Fighting loop continues until one of teams is defeated

        # time delay at end of fight
        if sim_speed == 1:
            print('\n')
            press_enter()
        time.sleep(2) if sim_speed == 2 else time.sleep(0)  # delay at end of each fighting round

        casualties = []  # Append here casualties from below for loop as they happen.

        print('=' * 78, '\nStart of round: ', roundNumber,
              '\n' + '=' * 78)  # Number of round
        print(zombieChar, '\n', familyChar,
              '\n' + '=' * 78)  # Zombies and Family characters going to fight that round

        # FIGHTING ROUND LOOP, each zombie strikes once, then round ends
        for strZombie in zombieChar:  # All zombies attack chosen family member in sequence. That is one round of fight.

            # time delay after each zombie attack
            if sim_speed == 1:
                time.sleep(0.3)
            elif sim_speed == 2:
                time.sleep(0.5)
            else:
                time.sleep(0)

            # Establishing who attacks who in this round:
            currentZombieStats = zombieStats[zombieChar.index(
                strZombie)]  # current zombie stats based on index number of the zombie name currently iterated

            # now stats of random family member
            # found right string in family list (step1)
            if familyChar:  # Checks if there is someone left alive from family.
                currentRandomFamilyName = familyChar[random.randint(0, len(familyChar) - 1)]

            else:  # No living family members
                break

            # step 2 assigning value as list found by index of step1 string
            currentRandomFamilyStats = familyStats[familyChar.index(currentRandomFamilyName)]
            # Prints who attacks who.
            print(strZombie, 'attacks', currentRandomFamilyName, 'and', end=' ')
            # Counting power, comparing and applying damage
            # counting power by physical + k6roll, comparing and adjusting HP
            zombiePower = currentZombieStats[0] + random.randint(1, 6)
            familyPower = currentRandomFamilyStats[0] + random.randint(1, 6)

            if zombiePower > familyPower:  # Zombie hits family
                # decrease HP by amount of power advantage
                powerAdvantage = zombiePower - familyPower  # (phys+k6)-(phys+k6)
                currentRandomFamilyStats[2] -= powerAdvantage  # decrease HP
                # ...adds amount of damage dealt msg...
                print('deals', powerAdvantage, 'damage', end='')

                if currentRandomFamilyStats[2] < 1:  # Family dead
                    del familyStats[familyChar.index(
                        currentRandomFamilyName)]  # remove dead family from stats list
                    familyChar.remove(
                        currentRandomFamilyName)  # removing dead family from string list
                    casualties.append(currentRandomFamilyName)  # for ongoing tracking by round
                    family_casualties.append(currentRandomFamilyName)  # for final summary
                    print(' (', currentRandomFamilyName, ' killed).', sep='')  # ...adds kills who? msg

                else:  # Family hit but survived
                    # Print HP left if family survived
                    print(' (HP left=', currentRandomFamilyStats[2], ').', sep='')

            elif zombiePower < familyPower:  # Family hits zombie
                powerAdvantage = familyPower - zombiePower  # (phys+k6)-(phys+k6)
                currentZombieStats[2] -= powerAdvantage  # decrease HP
                print('suffers', powerAdvantage, 'damage', end='')

                if currentZombieStats[2] < 1:  # Zombie dead
                    print(' (', strZombie, 'killed).', sep='')
                    casualties.append(
                        strZombie)  # Appends dead zombie into list of casualties.

                else:  # Zombie hit but survived
                    # Print HP left if zombie survived
                    print(' (HP left=', currentZombieStats[2], ').', sep='')

            else:  # Nobody has power advantage.
                print(' misses.')  # Counts as miss which is printed out.

        # COMBAT ROUND ENDS, prints round casualties and removes zombies fallen in that round
        if casualties:
            print('=' * 78, '\n', casualties, 'has been killed in this round')

            for dead in casualties:  # iterating through list of strings that contains current round casualties
                if dead in zombieChar:
                    del zombieStats[
                        zombieChar.index(dead)]  # remove dead zombie statistics
                    zombieChar.remove(dead)  # remove dead zombie from string list
                    zombiesPulped += 1

        roundNumber += 1  # rounds counter, loop back up to next round of fight

    # PRINTING END FIGHT SUMMARY
    print('=' * 78, '\nThe fight lasted ', roundNumber * 3,
          'seconds\n' + '=' * 78)
    print('Survivors are: ')
    for x in familyChar:
        print('', x)
    for x in zombieChar:
        print('', x)
    print('zombies pulped in this fight {zombiesPulped}. '
          'Family members killed: {family_casualties}'
          .format(zombiesPulped=zombiesPulped, family_casualties=family_casualties))
    print('=' * 78)

    # time delay at end of fight
    if sim_speed == 1:
        press_enter()
    time.sleep(4) if sim_speed == 2 else time.sleep(0)  # delay at end of each fighting round

    if len(familyChar) > 0:
        family_custom = 'continue'  # when family survived carry them into next family fight
    else:
        family_custom = 'dead'  # when no more family_fight() to trigger

    return family_custom, familyChar, familyStats, zombiesPulped


def family_gen(random_family):
    """ Generates/User input family names and random generates stats for them.
    :param  random_family: True or False - designed)
    :return: [familyChar], [familyStats]
    """
    familyChar = []

    if not random_family:  # user defined family names

        while True:
            name = input('Type family member name or enter to finish:  ')
            if not name:
                if not familyChar:
                    print('Must be at least one name.')
                    continue
                else:  # minimum one name and user hit enter
                    break

            if len(name) > 20:
                print('Name too large. Use no more than 20 characters.')
                continue

            familyChar.append(name.title())

    elif random_family:  # family size 1 - 8 , most likely  3-6 family , other ranges less likely
        k100_roll = random.randint(1, 100)
        size_f = 0

        if k100_roll in range(1, 51):
            size_f = random.randint(3, 5)  # 3 or 4 or 5 family members
        elif k100_roll in range(51, 81):
            size_f = int(random.choice('126'))  # 1 or 2 or 6 family members
        elif k100_roll in range(81, 101):
            size_f = int(random.choice('78'))  # 7 or 8 family members

        male_names = MALE_NAMES  # embedded list
        female_names = FEMALE_NAMES  # embedded list

        while True:
            if size_f == 2:
                if random.randint(1, 100) < 80:  # if family 2 members there is 80 % gender is opposite
                    familyChar.append(random.choice(male_names))
                    familyChar.append(random.choice(female_names))
                    break

            for index in range(size_f):
                gender = random.choice('mf')

                if gender == 'm':
                    familyChar.append(random.choice(male_names))

                elif gender == 'f':
                    familyChar.append(random.choice(female_names))
            break


    familyStats = []  # stats of family members [physical, mental, HP, morale]

    for i in familyChar:  # returns random stats of family members
        physical = random.randint(2, 5)
        mental = random.randint(2, 5)
        HP = physical * 2  # HP is double of physical
        morale = 3  # not implemented
        familyStats.append([physical, mental, HP, morale])

    assert len(familyChar) > 0, 'FAMILY_CHAR LIST IS EMPTY'

    return familyChar, familyStats


def fight(grid, zombies, population, pulped, rounds_passed, sim_speed):
    """ counts infected tiles, amount of zombies and defenders to fight, makes them fight, adds new infected zones based on human casualties
    # example use: grid_data, zombies, population, pulped, round_count = fight(grid=grid_data, zombies=5, population=1495, pulped=0, init_pop=1500, rounds_passed=26)
    :param grid: grid data list of lists with ASCII graph values that are single cell representation
    :param zombies: int e.g. 15
    :param population: int in range(200, 2501)
    :param pulped: int, 'dead' zombies
    :param rounds_passed will be concatenated with rounds_count and returned as new_time
    :param sim_speed in [1,2,3], int
    :return: updated grid, new zombies amount, new population amount, new pulped amount, new time
    """
    zombies_start_amount = zombies  # for tracking zombie&human casualties for printing out
    humans_start_amount = population

    # healthy_tiles, infected_tiles coord, grid_attacked coord

    infected_tiles = []  # expected format tuples of coord eg [(1, 4), (2, 3)]
    grid_attacked = []  # expected format tuples of coord eg [(1, 4), (2, 3)]
    healthy_tiles = 0
    rounds_count = 1  # tracks time of fight, each round 5 seconds, returns concatenated with rounds_passed parameter

    for y in range(len(grid)):  # iterates through each list contained in grid # y is instance of list
        """
        1. it searches grid to find infected tile
        2. when it find infected it search all 8 tiles around for healthy tile
        3. if healthy and not already in list, appends healthy into list and breaks
        # 1. counts healthy tiles,
        # 2. makes list of infected tiles coord eg [(1, 4), (2, 3)]
        # 3. makes list of grid_attacked coord eg [(1, 4), (2, 3)]
        """
        for x in range(len(grid[y])):  # iterates through all values contained in list instance y # x is instance of value

            if grid[y][x] in ['@', '~']:  # 1. counts healthy tiles,
                healthy_tiles += 1
            if grid[y][x] == '#':  # 2 & 3

                infected_tiles.append((y, x))  # 2. makes list of infected tiles coord eg [(1, 4), (2, 3)]

                # scan around infected tile for healthy tiles, add coord of first one to grid_attacked if not already present
                # area_scan = [(y-1, x), (y-1,x+1), (y,x+1), (y+1,x+1), (y+1,x), (y+1,x-1), (y,x-1), (y-1,x-1) ]  # N, NE, E, SE, S, SW, W, NW
                for ry, rx in [(y-1, x), (y-1, x+1), (y, x+1), (y+1, x+1), (y+1, x), (y+1, x-1), (y, x-1), (y-1, x-1)]:  # rx relative x ry relative y
                    try:  # ref 'fry65' affected by chosen family tile graphical representation
                        if ry >= 0 and rx >= 0 and grid[ry][rx] in ['@', '~'] and (ry, rx) not in grid_attacked:  # absolute coord must be 0+ otherwise they are out of grid
                            grid_attacked.append((ry, rx))  # 3. makes list of grid_attacked coord eg [(1, 4), (2, 3)]
                            break  # why it breaks ? Because infected tile found his victim healthy tile
                    except IndexError:  # in case searched coord is of out of range, except ignores error
                        pass

    # GUARD: sealed infection (no healthy tile adjacent to any infected tile)
    # has no victims to attack - dividing by zero below would crash the game.
    if not grid_attacked:
        print('The infection is sealed off - no victims left within reach.')
        return grid, zombies, population, pulped, rounds_passed, 'sealed'

    # REMOVING ATTACKED TILES IF NOT ENOUGH ZOMBIES - to maintain siege needed 1 + (3 * per extra cell)
    zombies_needed_for_siege = 1 + (3 * len(grid_attacked))

    # reduces attacked tiles if more than 1 and not enough zombies
    while len(grid_attacked) > 1 and zombies_needed_for_siege > zombies:

        del grid_attacked[random.randint(0, len(grid_attacked) - 1)]
        zombies_needed_for_siege -= 3

    # HOW MANY ZOMBIES ATTACKED SINGLE CELL - needed as argument for family_fight(), that many zombies will attack the family
    family_cache = round(zombies / len(grid_attacked))  # average number of zombies per attacked cell

    # DEFENDERS AGAINST ZOMBIES
    pop_fighting = int(population / healthy_tiles * len(grid_attacked))

    if pop_fighting < 1:  # minimum 1 stand to defend home
        print('# minimum 1 stand to defend home')  # DEBUGGING
        pop_fighting = 1

    if healthy_tiles == len(grid_attacked):  # last stand, every villager turns into defender
        print('last stand, every villager turns into defender')
        pop_fighting = population

    print('                 {pop_fighting} defenders       {len_grid_attacked} homes affected'
          .format(pop_fighting=pop_fighting, len_grid_attacked=len(grid_attacked)))  # 17 spaces to match "siege is broken, "
    print('=' * 79)
    if sim_speed in [2]:
        time.sleep(3)

    # MAIN FIGHT
    pile = 0  # amount of zombies pulped in one round
    bitten = 0  # amount of bitten, each 12 rounds that turns to zombies and resets
    bitten_to_zombie = 0

    if sim_speed == 1:
        press_enter()

    while zombies > 0 and pop_fighting > 0 or pop_fighting == 0 and bitten > 0:

        for i in range(zombies):  # one round, each zombie attack defender
            if pop_fighting > 0:
                if zombies > 1:
                    roll = random.randint(1, 100)

                else:  # let's increase chances of survival for last zombie by 2 times
                    roll = random.randint(1, 2)

                    if roll == 1:
                        roll = random.randint(1, 65)

                    else:
                        roll = random.randint(66, 90)  # human dead 66 - 85 or zombie pulped 86 - 90 # zombie doubles his chances

                if roll <= 65:
                    pass

                    # 40% for adding a bite when not already bitten
                    if pop_fighting > 1 and bitten < pop_fighting and random.randint(1, 100) <= 40:
                        # bitten = 1
                        # fighting = 2
                        # i = random(bitten: 1, fighting: 2)
                        # if i > bitten then bitten += 1
                        if random.randint(bitten, pop_fighting) > bitten:
                            bitten += 1

                            if bitten_to_zombie == 0:  # adding infection counter if not already running
                                bitten_to_zombie = rounds_count + 11  # infected turn into zombies each 60 seconds since first of them is bitten

                elif roll <= 85:  # roll 66 - 85 human dies, zombie raises
                    # how to find if one who died was bitten before ?
                    # pop_fighting = 2
                    # bitten = 1
                    # i = random.randint(1, pop_fighting:2)
                    # if i <= bitten then bitten -= 1
                    if bitten == 1 and pop_fighting == 1:  # when last defender that died was already bitten
                        bitten = 0

                    elif bitten > 0 and pop_fighting > 1 and random.randint(1, pop_fighting) <= bitten:  # check if dead human was bitten before, to remove amount of infected
                        bitten -= 1

                    print('human dies ', end='\n')
                    time.sleep(0.01) if sim_speed in [1, 2] else time.sleep(0)
                    pop_fighting -= 1
                    population -= 1
                    pile -= 1  # new zombie will raise

                else:  # roll 86 - 100 zombie pulped
                    print('zombie pulped ', end='\n')
                    time.sleep(0.01) if sim_speed in [1, 2] else time.sleep(0)

                    pulped += 1  # added to pulped bodies
                    pile += 1  # zombie will be removed

        rounds_count += 1

        # infected turn zombie
        if rounds_count == bitten_to_zombie:
            pile -= bitten
            print('\n{bitten} infected humans are turning into zombies !!!'.format(bitten=bitten))
            time.sleep(0.5) if sim_speed in [1, 2] else time.sleep(0)
            pop_fighting -= bitten
            population -= bitten
            bitten = 0
            bitten_to_zombie = 0

        zombies -= pile  # adjusting number of zombies by pulped/raised in round
        pile = 0  # resetting pulped pile

        # time delay between rounds
        time.sleep(0.2) if sim_speed in [1, 2] else time.sleep(0)  # delay at end of each fighting round

        if zombies < 1:  # new game condition
            print('\nZombies has been stopped. Humanity is saved')
            family_cache = 'humans_won'
            return grid, zombies, population, pulped, rounds_passed + rounds_count, family_cache

    # ADDING NEW INFECTED TILES
    # rule of thumb total infected tiles = population_removed / 4 | (pulped + zombies) / 4
    # minimum one infected tile should be added
    # infected tile should be added until rule of thumb is met or grid_attacked pool is depleted
    infected_tiles_amount = len(infected_tiles)
    infected_added_this_fight = 0
    while True:
        if population == 0:  # end game condition, turning all into infected

            for y, x in grid_attacked:  # e.g. [(4, 1), (4, 0)]
                grid[y][x] = '#'
                infected_added_this_fight += 1
            break

        # turn random choice tile from grid_attacked into infected
        temp_yx = random.choice(grid_attacked)  # tuple with y, x coord
        grid[temp_yx[0]][temp_yx[1]] = '#'
        grid_attacked.remove(temp_yx)
        infected_tiles_amount += 1
        infected_added_this_fight += 1

        # break loop when rule of thumb met or pool depleted
        if len(grid_attacked) == 0 or infected_tiles_amount >= round((pulped + zombies) / 4):  # RULE OF FUCKING THUMB MET
            break

    print('\n' + '=' * 79)
    print('Homes seized = {infected_added_this_fight}  Time = {rct_x5}s   '
          'Zombie increase = {zi}   '
          'Human dead = {hd}'
          .format(infected_added_this_fight=infected_added_this_fight,
                  rct_x5=rounds_count*5, zi=(zombies_start_amount - zombies) * -1,
                  hd=humans_start_amount - population))
    print('=' * 79)
    new_time = rounds_passed + rounds_count

    # time delay at end of fight
    if sim_speed == 1:
        press_enter()
    time.sleep(4) if sim_speed == 2 else time.sleep(0)  # delay at end of each fighting round
    assert population >= 0, 'Population amount to return in fight() -> less than zero.'

    return grid, zombies, population, pulped, new_time, family_cache


def gen_grid(population):
    """ Generates grid data (each house is one grid cell)
    :param population: eg 1125
    :return: grid_data eg [[▓,▓,▓], [▓,▓,▓]], houses_number e.g. 289
    """
    # grid amount must be less or equal to population eg grid_x * grid_y * 4 <= population
    y_example, x_example = 7, 7  # minimum grid covers population 200 (196), that is why gen_village has forced 200 population minimum
    y_lists = 7
    x_values = 7

    iteration = 0  # evens odds checks
    while True:
        iteration += 1
        if y_example * x_example * 4 > population:  # checks if next operation WON'T exceed allowable amount
            break
        else:
            y_lists, x_values = y_example, x_example  # example passed check, return values updated

        if iteration % 2:  # if odds
            x_example += 1
        elif not iteration % 2:  # if evens
            y_example += 1

    # list comprehension returns grid which (y * x * 4) == nearest <=population_size, e.g. grid (7 * 7) is most close and <= population 200
    grid = [['@'] * x_values for i in range(y_lists)]
    houses_number = x_values * y_lists

    return grid, houses_number


def intro_sim(story):  # Runs when user choose Intro Game
    """ Text intro for game take story string and prints it out by letter
    :return: None
    """
    # printing out the story by letter at speed defined in time.sleep below
    print('=' * 79)

    for item in story:
        print(item, end='', sep='')
        if item in '.?!':
            time.sleep(0.5)
            continue
        time.sleep(0.03)

    print('=' * 79)
    time.sleep(2)


def press_enter(text='PRESS ENTER'):
    """ Prints PRESS ENTER repeatedly until user presses enter, then breaks from loop
        if argument is provided in format text='something' it is used instead of default PRESS ENTER
    """
    while True:
        spam = input(text)
        if not spam:
            break


def village_gen(random_village):
    """ GENERATES RANDOM VILLAGE OR USER CUSTOMISED
    :takes True|False random True or custom False
    :returns village_name, pop_size, time
    """
    if not random_village:  # user designed village

        while True:  # return village name and correct size

            try:
                village_name, pop_size = input(
                    '\nEnter village name and population size '
                    'between 200 and 2500\nfor example: Yeovil 1500\n').split()
                if not pop_size.isdecimal():
                    print('Wrong format for population size. Enter integer.')
                    continue
                if not pop_size or int(pop_size) not in range(200, 2501):
                    continue
            except ValueError:
                print('Something went wrong. Try again.')
                continue

            else:
                print('Your choice is ', village_name, pop_size, 'Is that '
                                                                 'correct? '
                                                                 '(y)|(n)')
                spam = input()
                if spam.lower() == 'y':
                    pop_size = int(pop_size)  # must be turned to integer to prevent TypeError: '>' not supported between instances of 'int' and 'str' in gen_grid()
                    break
                else:
                    continue
        assert pop_size in range(200, 2501), 'population not 200-2500 NOT-RANDOM'
        assert village_name, 'user defined village has no name'

    else:  # random village
        village_name = random.choice(VILLAGE_NAMES)  # embedded list
        pop_size = random.randint(200, 2500)  # must be between 200 - 2500 for code consistency with alg1:min 4 pop per home alg2: chooses x,y grid size

    assert village_name, 'village name missing in gen function'
    assert pop_size, 'no population size generated in gen function'
    time_x = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return [village_name.title(), pop_size, time_x]


def user_menu_choice():
    """  MAIN MENU
    Can exit game on user choice 6
    :return: integer representing user choice from main menu
    """
    print('='*80)
    print('+' * 30 + ' OUTBREAK IN ZVILLE ' + '+' * 30)
    menu_choices = ['Intro Game', 'Start Random Sim', 'Start Designed Sim',
                    'Design Village', 'Design Family', 'Set Sim Speed', 'Exit']

    for item in menu_choices:
        print(str(menu_choices.index(item)) + '. ' + item +
              ' '.join(['' for i in range(21 - len(item))]) + '+')

    main_choice = []
    while main_choice not in range(len(menu_choices)):
        main_choice = input()
        if main_choice == str(menu_choices.index('Exit')):  # quits game if user chose '1'
            sys.exit()
        elif main_choice.isdigit() and int(main_choice) \
                in range(len(menu_choices)):  # user choses number in range of options available
            return int(main_choice)
        else:
            print('Choose number corresponding to an option')


def speed_round(kmh, delay, round_sec):
    """
    Calculates speed in meters per game round
    # How many meters zombies move in 5 sec game round at speed 1kmh ?
    # How many meters per second is 1 kilometer per hour = 1000 in 3600 =  10m in 36s = 10/36 in 1s = 10/36*5 in 1 round = 1.38m per round(5sec)
    # 1kmh = 1000m in 3600 seconds = 1000 in 720 game rounds = 1000/720m in 1 round = 1.38m per round(5sec)
    # answer is = 1.38m/round, so if zombies have speed 3.22kmh their game speed is 3.22 * 1.38mpr = 4.44 meters per 5 second round
    :param kmh: speed in kilometers per hour
    :param delay: delay caused by some stuff eg besieging houses, kmh=1/delay
    :param round_sec: length of game round/iteration per second
    :return: float (speed in meters per game iteration/round)
    """
    speed = (kmh * 1000 / 3600) / delay * round_sec
    return speed


def f_weather(daytime):
    """
    Generates list of strings depicting weather depending on time of day.
    :param daytime: 'day'|'night'
    :return: list of strings [wind strength, brightness, is_rain]
    """
    if daytime == 'day':
        weather = (('calm', 'calm', 'calm', 'light breeze', 'light breeze',
                    'light breeze', 'windy', 'windy', 'strong wind'),
                   ('sunshine', 'bright', 'bright', 'cloudy', 'cloudy',
                    'cloudy', 'dark'),
                   ('dry', 'dry', 'damp', 'light rain', 'rains'), ('is warm', 'is cool', 'is hot',
                                                                   'is cold', 'is moderately warm'))
        
        r_weather = ('It is {wth1} and {wth2}. Also {wth3} and {wth4}.'
                     .format(wth1=random.choice(weather[0]), wth2=random.choice(weather[1]),
                             wth3=random.choice(weather[2]), wth4=random.choice(weather[3])))

        return r_weather


def yes_or_no(question):  # Returns 'yes' or 'no' based on first letter of user input.

    while True:
        item = input(question)
        if not item or item[0].lower() not in ['y', 'n']:
            print('(y)es or (n)o are valid answers')
            continue
        elif item[0].lower() == 'y':
            return 'yes'
        elif item[0].lower() == 'n':
            return 'no'

def run_game():
    # variables setup
    sim_speed = 2  # need to be saved between simulations so its outside loop
    saved_family = ()  # tuple here will store designed family
    saved_village = ()  # tuple here will store designed village
    random_village = True
    random_family = True

    # MAIN LOOP
    while True:
        # SETTING_UP VARIABLES
        logging.info('Started main loop, # setting up variables')
        familyChar = []
        familyStats = []
        village_name = ''
        village_pop = 0

        # set up second game that had family or village designed
        if not random_family:
            familyChar = list(saved_family[0])  # tuple to list
            familyStats = list(saved_family[1])  # tuple to list
        if not random_village:
            village_name = saved_village[0]
            village_pop = saved_village[1]
            real_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            real_time = None  # random village: village_gen() sets a fresh timestamp

        intro_family, spam = family_gen(True)
        initial_wave = len(intro_family)
        patient_zero = random.choice(intro_family)
        zombies_win = False  # useful for end game code

        # MAIN MENU CODE
        logging.info('User menu loop')
        while True:  # Handles user menu choices before game starts
            # user_menu_choice(), # Main game menu returns integer
            main_choice = user_menu_choice()

            if main_choice == 0:  # Intro game
                intro_sim(STORY)  # Intro story
                random_family = True
                random_village = True
                village_name, village_pop, real_time = village_gen(random_village)
                familyChar, familyStats = family_gen(random_family)
                sim_speed = 1
                break

            elif main_choice == 5:  # Set Sim Speed
                while True:
                    try:
                        print(' Set sim speed: '.center(50, '='))
                        print('Choose digit to set simulation speed')
                        print('\n1 - controlled by user pressing or holding enter key\n\n'
                              '2 - controlled by time intervals (default speed)\n\n3 - instant '
                              'simulation running to the end')
                        sim_speed = int(input())
                        if sim_speed not in [1, 2, 3]:
                            raise ValueError
                        print_s = ' SPEED SET = {sim_speed} '.format(sim_speed=sim_speed)
                        print(print_s.center(50, '+'))
                        break
                    except ValueError:
                        print('Type an integer in range 1-3'.center(50, '='))
                continue

            elif main_choice == 1:  # Start Random Sim, will reset designed village and designed family
                random_family = True
                random_village = True
                familyChar, familyStats = family_gen(random_family)
                village_name, village_pop, real_time = village_gen(random_village)
                break

            elif main_choice == 2:  # Start Designed Sim, make checks whether family
                # or village are designed by user and asks for confirmation
                if not random_family and not random_village:
                    print('Family: ' + ' '.join(familyChar), '\nvillage is: ', village_name,
                          village_pop, 'sim speed =', sim_speed)
                elif not random_family and random_village:
                    print('Family: ' + ' '.join(familyChar), '\nVillage name and size will be random '
                          'and sim speed =', sim_speed)
                    village_name, village_pop, real_time = village_gen(random_village)  # case where only village is random,
                    # if above is not generated here causes IndexError: list index out of range at introduction
                elif random_family and not random_village:
                    print('Village: ', village_name, village_pop, '\nFamily members will be random and '
                          'sim speed =', sim_speed)
                    familyChar, familyStats = family_gen(random_family)
                else:
                    print('Nothing designed yet.')
                    continue
                if yes_or_no('Do you want to start simulation with those settings?') == 'no':
                    print('\nSetting village and family to random.')
                    random_family = True
                    familyChar = []
                    familyStats = []
                    random_village = True
                    village_name, village_pop, real_time = None, None, None
                    continue
                else:
                    break  # in case user accept custom settings game starts with them

            elif main_choice == 3:  # Design Village
                random_village = False
                village_name, village_pop, real_time = village_gen(random_village)
                saved_village = (village_name, village_pop)  # retaining village data for next games
                continue
            elif main_choice == 4:  # Design Family
                random_family = False
                familyChar, familyStats = family_gen(random_family)
                saved_family = (tuple(familyChar), tuple(familyStats))  # saves family for next game, must be tuple to NOT reference familyChar familyStats lists
                continue
            elif main_choice == 6:  # Exit Sim
                sys.exit()

        # BEGINNING SCENE
        logging.info('Beginning scene.')
        print('='*79)
        story2 = (
            'Village {Yeovil}  {date_time}\npopulation size {p1530}\n{r_weather}\nThere {are}'
            '{John_and_Mark}\n...{doing_shopping}.\nAll of sudden {patient_zero} falls on the '
            'ground, pale like snow and is all in tremors...\n').format(
                Yeovil=village_name, date_time=real_time, p1530=str(village_pop),
                r_weather=f_weather('day'), are='is ' if len(intro_family) == 1 else 'are ',
                John_and_Mark=', '.join(intro_family), doing_shopping=random.choice(LOCATIONS),
                patient_zero=patient_zero)

        twist_a = (
            'Everybody are shocked.\n{random_intro_family} crouches trying to help and '
            'something terrific happens...\n{patient_zero} turns into a zombie and attacks '
            'the living!\nBlood rushes forth...\n'
            'Soon there are {initial_wave} zombies shuffling toward nearest house...\n\n')\
            .format(random_intro_family=random.choice(intro_family),
                    patient_zero=patient_zero, initial_wave=initial_wave)

        twist_b = (
            'There is nobody at hand to help. After a minute someone notices '
            'lying body\n... and runs away.\nMeanwhile {patient_zero} arises as a'
            ' zombie and shuffles toward nearest house.\nThere is'
            ' just this one zombie to brave new world...\n\n').format(patient_zero=patient_zero)

        # how fast story is printed out
        if sim_speed == 1:
            story2_delay = 0.03
        elif sim_speed == 2:
            story2_delay = 0.02
        else:
            story2_delay = 0

        # printing out above story with correct twist
        narration = story2
        while True:
            for item in narration:
                print(item, end='')
                time.sleep(story2_delay)
            if narration in [twist_a, twist_b]:
                break
            elif len(intro_family) != 1:
                intro_family.remove(patient_zero)
                narration = twist_a
            else:
                narration = twist_b

        # time delay after intro scene
        press_enter() if sim_speed in [1, 2] else time.sleep(0)

        # NOW BUNCH OF VARIABLES FOR COMING SIMULATION
        logging.info('Bunch of variables after beginning scene.')
        pulped_body = 0
        grid_data, houses_number   = gen_grid(village_pop)             # takes: population size, returns: grid_data (list of lists) and houses_number(integer)
        family_custom = False                                                 # Is family customised and saved by user ? Used for family_fight()
        incubation_time = 12                                                  # x5 seconds (one round) Virus latency, how long until infected turns zombie
        current_pop     = village_pop - initial_wave                          # amount of population now, integer
        current_zombies = initial_wave                                        # amount of zombies now, integer

        # various speed parameters

        zed_speed_kmh   = 3.22                                              # set zeds speed here
        # how hard for zombies is to move forward (home fortifications), used to calculate average zeds speed
        obstacle_level  = 4
        # how many seconds are in one round
        round_sec = 5
        # speed_round() - average zombie speed per round
        zed_speed       = speed_round(zed_speed_kmh, obstacle_level, round_sec)
        # last amount of zombies per cell attacked, also used for human win condition check (turns to string and ends game)
        family_cache = 0
        # rounds counter
        round_count     = 1
        timer = [0, 0]  # minutes, seconds
        # how much rounds it take to move the swarm to next fight ?
        countdown_set = int(25 / zed_speed) + 1  # 25 meters distance / zed speed decreased + 1 because we round up to prevent exception if 0

        # CHOOSING RANDOM TILES FOR PATIENT ZERO AND FAMILY HOUSE LOCATION
        logging.info('# CHOOSING RANDOM TILES FOR PATIENT ZERO AND FAMILY HOUSE LOCATION')
        # first infected cell
        temp_x = random.randint(0, len(grid_data)-1)
        grid_data[temp_x][random.randint(0, len(grid_data[temp_x])-1)] = '#'

        # family-cell location
        while True:  # loop asserts family-cell not infected
            int_y = random.randint(0, len(grid_data) - 1)  # (y coord),(eg 5) represent list number in grid data
            int_x = random.randint(0, len(grid_data[0]) - 1)  # x coord eg 0 represent value number in random list inside grid_data
            family_coord = (int_y, int_x)  # tuple (y, x) eg (5, 0) < - list 5 value 0 of grid_data, is checked after fight and when is '#' triggers family_fight()

            if grid_data[int_y][int_x] != '#':  # checking if chosen coord doesn't contain infected tile
                grid_data[int_y][int_x] = '~'  # turning grid representation to family icon if not infected tile
                break

        # INITIAL DATA PRINTED OUT
        logging.info('# INITIAL DATA PRINTED OUT')
        print('=' * 79)
        print('zombie speed =', zed_speed_kmh, 'kmh')
        print('population of humans = {current_pop}'.format(current_pop=current_pop))
        print('virus incubation time = 60 seconds')
        print_s = ' {village_name}  {village_pop} villagers '\
            .format(village_name=village_name.upper(), village_pop=village_pop)
        print(print_s.center(79, '='))  # Prints village name and population above grid

        # draws grid for first time with one infected cell and with family location in bright cell
        draw_grid_data(grid_data)
        print('=' * 79)

        print('Zombies head toward first house. Victims are unsuspecting...\n')

        # first game help message
        if main_choice == 0:
            print('=' * 79)
            print('On village map grid there is one most bright cell. When infection zone reaches\n'
                  'that spot, family fight is triggered. One family is chosen as example, to\n'
                  'represent simulation in more personal and detailed way.')
            print('=' * 79)

        # time delay after printing grid for the first time
        if sim_speed in [1, 2]:
            press_enter(text='PRESS ENTER TO START APOCALYPSE')
        else:
            time.sleep(0)

        # MAIN LOOP FOR VIRUS SPREAD, iteration 5 sec
        logging.info('# MAIN LOOP FOR VIRUS SPREAD')
        while True:
            # ZOMBIES vs VILLAGERS FIGHT INSTANCE
            if countdown_set == 0:
                print('=' * 79)
                print('defences shattered, {current_zombies} zombies attack !'
                      .format(current_zombies=current_zombies))
                print('=' * 79)

                # fight() and its arguments
                grid_data, current_zombies, current_pop, pulped_body, round_count, family_cache = \
                    fight(grid_data, current_zombies, current_pop, pulped_body, round_count,
                                 sim_speed)
                if family_cache in ('humans_won', 'sealed'):  # check for end game condition
                    break

                # after each fight draw new grid data
                draw_grid_data(grid_data)

                # FAMILY FIGHT SECTION family_fight()
                logging.debug(' # FAMILY FIGHT SECTION')
                # checks if family alive and if family tile in infected cell, if yes triggers family_fight()
                if family_custom != 'dead' and grid_data[family_coord[0]][family_coord[1]] == '#':

                    # FAMILY_FIGHT() FUNCTION RUNS HERE !
                    family_custom, familyChar, familyStats, zombiesPulped = \
                        family_fight(family_cache, familyChar, familyStats, sim_speed,
                                            current_pop, current_zombies)

                    current_zombies -= zombiesPulped  # reducing amount of zombies by those pulped by family
                    pulped_body += zombiesPulped
                    if current_zombies < 1:
                        print('Family involvement helped to stop the apocalypse. Humans won !')
                        break
                # FAMILY FIGHT SECTION ENDS

                # how much rounds it take to move the swarm to next fight ?
                countdown_set = int(25 / zed_speed) + 1  # 25 meters to go / zombie game speed + 1 because we round up to prevent exception if 0

                print('\npopulation of humans  = {current_pop}'.format(current_pop=current_pop))
                print('population of zombies = {current_zombies}     pulped bodies = {pulped_body}\n'
                      .format(current_zombies=current_zombies, pulped_body=pulped_body))

                # time delay at end of fight
                if sim_speed == 1:
                    press_enter()
                time.sleep(4) if sim_speed == 2 else time.sleep(0)

            # VARIOUS
            logging.debug('# VARIOUS')
            countdown_set -= 1

            if current_pop < 1:  # check for new game condition
                zombies_win = True
                break

            # iteration + 1 counter update
            round_count += 1

            # updating time 5 seconds per iteration, translating 60s to 1m,
            timer[1] += 5  # seconds
            if timer[1] == 60:
                timer[1] = 0
                timer[0] += 1  # minutes

            # time delay for zombies moving
            time.sleep(0.05) if sim_speed in [1, 2] else time.sleep(0)
            print('{timer_min}:{timer_sec} min passed'.format(timer_min=timer[0], timer_sec=timer[1]))

        if zombies_win:
            print('The village has been wiped out in {timer_m}:{timer_s} min'.format(timer_m=timer[0],
                                                                                     timer_s=timer[1]))
            print('Zombies are crawling among smoldering ruins of {village_name}.'
                  .format(village_name=village_name))
            print('Pulped corpses left for eating = {pulped_body}.'.format(pulped_body=pulped_body))

        # PLAY AGAIN ?
        logging.info('# PLAY AGAIN ?')
        answer = yes_or_no('Do you want to run simulation again ?')

        if answer == 'no' and current_zombies > 1:  # no, zombies won
            print(' ZOMBIES '.center(80, '+'), '\n')
            time.sleep(0.5)
            print(' M O A N '.center(80, '@'))
            break
        elif answer == 'no':  # no, humans won
            break

        else:  # user choose new game, intro game speed will change to default
            if sim_speed == 1:
                sim_speed = 2

if __name__ == '__main__':
    try:
        run_game()
    except Exception:
        traceback.print_exc()
        try:
            input('\nSomething went wrong - press Enter to close.')
        except EOFError:
            pass
