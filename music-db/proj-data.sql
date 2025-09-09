-- Data prepared by Lyndon Hallett, lhallett@ualberta.ca, and published on Oct 4, 2022
-- Data Revised on Oct 6, 2022 to cover more test cases
-- Data Revised on Oct 7, 2022 to cover more test cases

PRAGMA foreign_keys = ON;


insert into users values ('u10','Davood Rafiei', 'Teaching291');
insert into users values ('u20','Hamed Mirzaei', 'idk');
insert into users values ('u30','Lyndon Hallett', '123abc');
insert into users values ('u40','Connor McDavid', 'YakupovsBestFriend');
insert into users values ('u50','Justin Trudeau', 'SchoolTeacher394');


insert into songs values (5, 'Wavin flag', 220);
insert into songs values (10, 'Nice for what', 210);
insert into songs values (11, 'Hold on, we are going home', 227);
insert into songs values (13, 'Tonight (Im Lovin You)', 225);
insert into songs values (15, 'Where have you been', 190);
insert into songs values (16, 'SHM', 205);
insert into songs values (17, 'We found love', 222);
insert into songs values (19, 'Complicated', 199);
insert into songs values (20, 'Girlfriend', 211);
insert into songs values (23, 'My heart will go on', 195);
insert into songs values (26, 'Tiny Dancer', 211);
insert into songs values (27, 'Can you feel the love tonight', 245);
insert into songs values (30, 'Could you be loved', 215);
insert into songs values (31, 'One love', 216);
insert into songs values (34, 'Peaches', 187);
insert into songs values (35, 'Baby', 190);
insert into songs values (36, 'Sorry', 234);
insert into songs values (40, 'Waka Waka', 227);
insert into songs values (41, 'Girl like me', 233);
insert into songs values (45, 'Summer', 219);


insert into sessions values ('u10', 1, '2022-09-27', '2022-09-28');
insert into sessions values ('u10', 2, '2022-09-28', '2022-10-02');
insert into sessions values ('u10', 3, '2022-10-02', '2022-10-03');
insert into sessions values ('u20', 1, '2022-09-25', '2022-09-27');
insert into sessions values ('u20', 2, '2022-09-25', '2022-09-26');
insert into sessions values ('u20', 3, '2022-09-26', '2022-09-28');
insert into sessions values ('u20', 4, '2022-09-28', '2022-09-29');
insert into sessions values ('u20', 5, '2022-09-27', '2022-09-29');
insert into sessions values ('u30', 1, '2022-10-06', '2022-10-07');
insert into sessions values ('u30', 2, '2022-10-07', '2022-10-09');
insert into sessions values ('u30', 3, '2021-10-18', '2021-10-25');
insert into sessions values ('u30', 4, '2020-10-14', '2020-10-20');
insert into sessions values ('u40', 1, '2022-11-14', '2022-11-16');
insert into sessions values ('u40', 2, '2022-11-15', '2022-11-20');
insert into sessions values ('u40', 3, '2022-11-18', '2022-11-20');
insert into sessions values ('u40', 4, '2022-12-24', '2022-12-26');
insert into sessions values ('u50', 1, '2022-04-28', '2022-04-40');
insert into sessions values ('u50', 2, '2022-09-02', '2022-09-04');
insert into sessions values ('u50', 3, '2003-10-03', '2003-10-15');

insert into listen values ('u10', 1, 5, 1.2);
insert into listen values ('u10', 1, 23, 2.4);
insert into listen values ('u10', 1, 11, 2.0);
insert into listen values ('u10', 2, 23, 2.4);
insert into listen values ('u10', 2, 26, 4.7);
insert into listen values ('u10', 2, 31, 9.9);
insert into listen values ('u10', 2, 41, 7.3);
insert into listen values ('u10', 2, 16, 4.1);
insert into listen values ('u10', 3, 27, 3);
insert into listen values ('u10', 3, 30, 4);
insert into listen values ('u10', 3, 31, 4.5);
insert into listen values ('u20', 1, 30, 8.1);
insert into listen values ('u20', 1, 35, 40);
insert into listen values ('u20', 1, 34, 3);
insert into listen values ('u20', 2, 40, 0.2);
insert into listen values ('u20', 3, 45, 5);
insert into listen values ('u20', 3, 19, 4.3);
insert into listen values ('u20', 4, 20, 3);
insert into listen values ('u20', 4, 23, 4.2);
insert into listen values ('u20', 4, 5, 2.5);
insert into listen values ('u20', 4, 16, 6.3);
insert into listen values ('u30', 1, 16, 2.8);
insert into listen values ('u30', 2, 31, 1.1);
insert into listen values ('u30', 2, 30, 3.9);
insert into listen values ('u30', 3, 31, 8.1);
insert into listen values ('u30', 4, 31, 1.9);
insert into listen values ('u40', 1, 26, 5.6);
insert into listen values ('u40', 2, 20, 5.9);
insert into listen values ('u40', 2, 41, 2.2);
insert into listen values ('u40', 3, 31, 2.9);
insert into listen values ('u40', 3, 30, 5.4);
insert into listen values ('u40', 3, 34, 6.4);
insert into listen values ('u40', 3, 45, 2);
insert into listen values ('u40', 3, 35, 6.2);
insert into listen values ('u50', 1, 27, 2.6);
insert into listen values ('u50', 1, 45, 3.3);
insert into listen values ('u50', 1, 31, 8);
insert into listen values ('u50', 1, 36, 2.6);
insert into listen values ('u50', 1, 16, 3.3);
insert into listen values ('u50', 1, 5, 8);
insert into listen values ('u50', 1, 23, 2.6);
insert into listen values ('u50', 2, 45, 9.2);
insert into listen values ('u50', 2, 5, 3.2);
insert into listen values ('u50', 2, 40, 8.8);
insert into listen values ('u50', 2, 23, 2.1);
insert into listen values ('u50', 3, 16, 4.4);
insert into listen values ('u50', 3, 27, 3.7);
insert into listen values ('u50', 3, 30, 2.9);


insert into playlists values (30, 'Songs for 291', 'u10');
insert into playlists values (40, 'Chill songs', 'u20');
insert into playlists values (20, 'Motivation mix', 'u20');
insert into playlists values (10, 'Vibes', 'u30');
insert into playlists values (50, 'Feels', 'u30');
insert into playlists values (70, 'Relax, Chillax', 'u30');
insert into playlists values (80, 'Warmup mix', 'u40');
insert into playlists values (60, 'Parliamentary Jams', 'u50');
insert into playlists values (90, 'Eveything Mix', 'u50');


insert into plinclude values (30, 10, 1);
insert into plinclude values (30, 11, 2);
insert into plinclude values (30, 5, 3);
insert into plinclude values (30, 34, 4);
insert into plinclude values (40, 16, 1);
insert into plinclude values (40, 23, 2);
insert into plinclude values (20, 27, 1);
insert into plinclude values (20, 31, 2);
insert into plinclude values (20, 41, 3);
insert into plinclude values (20, 35, 4);
insert into plinclude values (20, 34, 5);
insert into plinclude values (20, 30, 6);
insert into plinclude values (10, 20, 1);
insert into plinclude values (10, 19, 2);
insert into plinclude values (10, 34, 3);
insert into plinclude values (50, 40, 1);
insert into plinclude values (70, 41, 1);
insert into plinclude values (70, 27, 2);
insert into plinclude values (70, 35, 3);
insert into plinclude values (70, 45, 4);
insert into plinclude values (70, 31, 5);
insert into plinclude values (70, 26, 6);
insert into plinclude values (70, 17, 7);
insert into plinclude values (70, 16, 8);
insert into plinclude values (70, 40, 9);
insert into plinclude values (80, 23, 1);
insert into plinclude values (80, 5, 2);
insert into plinclude values (60, 27, 1);
insert into plinclude values (60, 45, 2);
insert into plinclude values (60, 31, 3);
insert into plinclude values (60, 36, 4);
insert into plinclude values (60, 16, 1);
insert into plinclude values (60, 5, 2);
insert into plinclude values (60, 23, 3);
insert into plinclude values (60, 41, 4);
insert into plinclude values (60, 11, 3);
insert into plinclude values (60, 19, 4);
insert into plinclude values (90, 5, 1);
insert into plinclude values (90, 10, 2);
insert into plinclude values (90, 11, 3);
insert into plinclude values (90, 15, 5);
insert into plinclude values (90, 16, 6);
insert into plinclude values (90, 17, 7);
insert into plinclude values (90, 19, 8);
insert into plinclude values (90, 20, 9);
insert into plinclude values (90, 23, 10);
insert into plinclude values (90, 26, 11);
insert into plinclude values (90, 27, 12);
insert into plinclude values (90, 30, 13);
insert into plinclude values (90, 31, 14);
insert into plinclude values (90, 34, 15);
insert into plinclude values (90, 35, 16);
insert into plinclude values (90, 36, 17);
insert into plinclude values (90, 40, 18);
insert into plinclude values (90, 41, 19);
insert into plinclude values (90, 45, 20);


insert into artists values ('a10', 'Drake', 'Canada', 'Drizzy227');
insert into artists values ('a20', 'Bob Ezrin', 'Canadian', 'WayOutdated');
insert into artists values ('a30', 'Rihanna', 'Barbadian', 'QueenRiRi9173');
insert into artists values ('a40', 'Avril Lavigne', 'Canadian', 'C0MpL1c4TED');
insert into artists values ('a50', 'Celine Dion', 'Canadian', 'IbTtHdGo3810!');
insert into artists values ('a60', 'Elton John', 'United Kingdom', 'PianoExpert814');
insert into artists values ('a70', 'Bob Marley', 'Jamaican', 'JongaThebest^^');
insert into artists values ('a80', 'Justin Bieber', 'Canadian', 'CnDnPopstar948');
insert into artists values ('a90', 'Shakira', 'Colombian', 'AccidentallyCommitedTaxFraud');
insert into artists values ('a100', 'Enrique Iglesias', 'Spain', 'IntlIcon84!8*#$');
insert into artists values ('a110', 'Calvin Harris', 'United Kingdom', 'ILikeSummer8984');
insert into artists values ('a120', 'Ludacris', 'USA', 'Password');


insert into perform values ('a10', 5);
insert into perform values ('a20', 10);
insert into perform values ('a20', 11);
insert into perform values ('a30', 15);
insert into perform values ('a30', 16);
insert into perform values ('a30', 17);
insert into perform values ('a110', 17);
insert into perform values ('a40', 19);
insert into perform values ('a40', 20);
insert into perform values ('a50', 23);
insert into perform values ('a60', 26);
insert into perform values ('a60', 27);
insert into perform values ('a70', 30);
insert into perform values ('a70', 31);
insert into perform values ('a80', 34);
insert into perform values ('a80', 35);
insert into perform values ('a120', 35);
insert into perform values ('a80', 36);
insert into perform values ('a90', 40);
insert into perform values ('a90', 41);
insert into perform values ('a110', 45);
insert into perform values ('a100', 13);









