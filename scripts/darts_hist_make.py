import json,re,sys
T={}
def add(name,rows):
    for line in rows.strip().splitlines():
        p=[x.strip() for x in line.split(';')]
        if len(p)<4 or not p[1]: continue
        y=int(re.match(r'\d{4}',p[0]).group(0))
        if y>=2026: continue
        n=name+(' (Februar)' if 'Feb' in p[0] else ' (Dezember)' if 'Dec' in p[0] else '')
        T.setdefault(y,[]).append({"n":n,"w":p[1],"s":p[2].replace('–',':').replace('-',':'),"r":p[3]})
add("PDC Darts-WM","""1994;Dennis Priestley;6–1;Phil Taylor
1995;Phil Taylor;6–2;Rod Harrington
1996;Phil Taylor;6–4;Dennis Priestley
1997;Phil Taylor;6–3;Dennis Priestley
1998;Phil Taylor;6–0;Dennis Priestley
1999;Phil Taylor;6–2;Peter Manley
2000;Phil Taylor;7–3;Dennis Priestley
2001;Phil Taylor;7–0;John Part
2002;Phil Taylor;7–0;Peter Manley
2003;John Part;7–6;Phil Taylor
2004;Phil Taylor;7–6;Kevin Painter
2005;Phil Taylor;7–4;Mark Dudbridge
2006;Phil Taylor;7–0;Peter Manley
2007;Raymond van Barneveld;7–6;Phil Taylor
2008;John Part;7–2;Kirk Shepherd
2009;Phil Taylor;7–1;Raymond van Barneveld
2010;Phil Taylor;7–3;Simon Whitlock
2011;Adrian Lewis;7–5;Gary Anderson
2012;Adrian Lewis;7–3;Andy Hamilton
2013;Phil Taylor;7–4;Michael van Gerwen
2014;Michael van Gerwen;7–4;Peter Wright
2015;Gary Anderson;7–6;Phil Taylor
2016;Gary Anderson;7–5;Adrian Lewis
2017;Michael van Gerwen;7–3;Gary Anderson
2018;Rob Cross;7–2;Phil Taylor
2019;Michael van Gerwen;7–3;Michael Smith
2020;Peter Wright;7–3;Michael van Gerwen
2021;Gerwyn Price;7–3;Gary Anderson
2022;Peter Wright;7–5;Michael Smith
2023;Michael Smith;7–4;Michael van Gerwen
2024;Luke Humphries;7–4;Luke Littler
2025;Luke Littler;7–3;Michael van Gerwen""")
add("World Matchplay","""1994;Larry Butler;16-12;Dennis Priestley
1995;Phil Taylor;16-11;Dennis Priestley
1996;Peter Evison;16-14;Dennis Priestley
1997;Phil Taylor;16-11;Alan Warriner
1998;Rod Harrington;19-17;Ronnie Baxter
1999;Rod Harrington;19-17;Peter Manley
2000;Phil Taylor;18-12;Alan Warriner
2001;Phil Taylor;18-10;Richie Burnett
2002;Phil Taylor;18-16;John Part
2003;Phil Taylor;18-12;Wayne Mardle
2004;Phil Taylor;18-8;Mark Dudbridge
2005;Colin Lloyd;18-12;John Part
2006;Phil Taylor;18-11;James Wade
2007;James Wade;18-7;Terry Jenkins
2008;Phil Taylor;18-9;James Wade
2009;Phil Taylor;18-4;Terry Jenkins
2010;Phil Taylor;18-12;Raymond van Barneveld
2011;Phil Taylor;18-8;James Wade
2012;Phil Taylor;18-15;James Wade
2013;Phil Taylor;18-13;Adrian Lewis
2014;Phil Taylor;18-9;Michael van Gerwen
2015;Michael van Gerwen;18-12;James Wade
2016;Michael van Gerwen;18-10;Phil Taylor
2017;Phil Taylor;18-8;Peter Wright
2018;Gary Anderson;21-19;Mensur Suljović
2019;Rob Cross;18-13;Michael Smith
2020;Dimitri Van den Bergh;18-10;Gary Anderson
2021;Peter Wright;18-9;Dimitri Van den Bergh
2022;Michael van Gerwen;18-14;Gerwyn Price
2023;Nathan Aspinall;18-6;Jonny Clayton
2024;Luke Humphries;18-15;Michael van Gerwen
2025;Luke Littler;18-13;James Wade""")
add("World Grand Prix","""1998;Phil Taylor;13-8;Rod Harrington
1999;Phil Taylor;6-1;Shayne Burgess
2000;Phil Taylor;6-1;Shayne Burgess
2001;Alan Warriner;8-2;Roland Scholten
2002;Phil Taylor;7-3;John Part
2003;Phil Taylor;7-2;John Part
2004;Colin Lloyd;7-3;Alan Warriner
2005;Phil Taylor;7-1;Colin Lloyd
2006;Phil Taylor;7-4;Terry Jenkins
2007;James Wade;6-3;Terry Jenkins
2008;Phil Taylor;6-2;Raymond van Barneveld
2009;Phil Taylor;6-3;Raymond van Barneveld
2010;James Wade;6-3;Adrian Lewis
2011;Phil Taylor;6-3;Brendan Dolan
2012;Michael van Gerwen;6-4;Mervyn King
2013;Phil Taylor;6-0;Dave Chisnall
2014;Michael van Gerwen;5-3;James Wade
2015;Robert Thornton;5-4;Michael van Gerwen
2016;Michael van Gerwen;5-2;Gary Anderson
2017;Daryl Gurney;5-4;Simon Whitlock
2018;Michael van Gerwen;5-2;Peter Wright
2019;Michael van Gerwen;5-2;Dave Chisnall
2020;Gerwyn Price;5-2;Dirk van Duijvenbode
2021;Jonny Clayton;5-1;Gerwyn Price
2022;Michael van Gerwen;5-3;Nathan Aspinall
2023;Luke Humphries;5-2;Gerwyn Price
2024;Mike De Decker;6-4;Luke Humphries
2025;Luke Littler;6-1;Luke Humphries""")
add("UK Open","""2003;Phil Taylor;18–8;Shayne Burgess
2004;Roland Scholten;11–6;John Part
2005;Phil Taylor;13–7;Mark Walsh
2006;Raymond van Barneveld;13–7;Barrie Bates
2007;Raymond van Barneveld;16–8;Vincent van der Voort
2008;James Wade;11–7;Gary Mawson
2009;Phil Taylor;11–6;Colin Osborne
2010;Phil Taylor;11–5;Gary Anderson
2011;James Wade;11–8;Wes Newton
2012;Robert Thornton;11–5;Phil Taylor
2013;Phil Taylor;11–4;Andy Hamilton
2014;Adrian Lewis;11–1;Terry Jenkins
2015;Michael van Gerwen;11–5;Peter Wright
2016;Michael van Gerwen;11–4;Peter Wright
2017;Peter Wright;11–6;Gerwyn Price
2018;Gary Anderson;11–7;Corey Cadby
2019;Nathan Aspinall;11–5;Rob Cross
2020;Michael van Gerwen;11–9;Gerwyn Price
2021;James Wade;11–5;Luke Humphries
2022;Danny Noppert;11–10;Michael Smith
2023;Andrew Gilding;11–10;Michael van Gerwen
2024;Dimitri Van den Bergh;11–10;Luke Humphries
2025;Luke Littler;11–2;James Wade""")
add("Grand Slam of Darts","""2007;Phil Taylor;18–11;Andy Hamilton
2008;Phil Taylor;18–9;Terry Jenkins
2009;Phil Taylor;16–2;Scott Waites
2010;Scott Waites;16–12;James Wade
2011;Phil Taylor;16–4;Gary Anderson
2012;Raymond van Barneveld;16–14;Michael van Gerwen
2013;Phil Taylor;16–6;Robert Thornton
2014;Phil Taylor;16–13;Dave Chisnall
2015;Michael van Gerwen;16–13;Phil Taylor
2016;Michael van Gerwen;16–8;James Wade
2017;Michael van Gerwen;16–12;Peter Wright
2018;Gerwyn Price;16–13;Gary Anderson
2019;Gerwyn Price;16–6;Peter Wright
2020;José de Sousa;16–12;James Wade
2021;Gerwyn Price;16–8;Peter Wright
2022;Michael Smith;16–5;Nathan Aspinall
2023;Luke Humphries;16–8;Rob Cross
2024;Luke Littler;16–3;Martin Lukeman
2025;Luke Littler;16–11;Luke Humphries""")
add("Premier League","""2005;Phil Taylor;16–4;Colin Lloyd
2006;Phil Taylor;16–6;Roland Scholten
2007;Phil Taylor;16–6;Terry Jenkins
2008;Phil Taylor;16–8;James Wade
2009;James Wade;13–8;Mervyn King
2010;Phil Taylor;10–8;James Wade
2011;Gary Anderson;10–4;Adrian Lewis
2012;Phil Taylor;10–7;Simon Whitlock
2013;Michael van Gerwen;10–8;Phil Taylor
2014;Raymond van Barneveld;10–6;Michael van Gerwen
2015;Gary Anderson;11–7;Michael van Gerwen
2016;Michael van Gerwen;11–3;Phil Taylor
2017;Michael van Gerwen;11–10;Peter Wright
2018;Michael van Gerwen;11–4;Michael Smith
2019;Michael van Gerwen;11–5;Rob Cross
2020;Glen Durrant;11–8;Nathan Aspinall
2021;Jonny Clayton;11–5;José de Sousa
2022;Michael van Gerwen;11–10;Joe Cullen
2023;Michael van Gerwen;11–5;Gerwyn Price
2024;Luke Littler;11–7;Luke Humphries
2025;Luke Humphries;11–8;Luke Littler""")
add("Players Championship Finals","""2009;Phil Taylor;16-9;Robert Thornton
2010;Paul Nicholson;13-11;Mervyn King
2011 (Feb);Phil Taylor;13-12;Gary Anderson
2011 (Dec);Kevin Painter;13-9;Mark Webster
2012;Phil Taylor;13-6;Kim Huybrechts
2013;Michael van Gerwen;11-7;Phil Taylor
2014;Gary Anderson;11-6;Adrian Lewis
2015;Michael van Gerwen;11-6;Adrian Lewis
2016;Michael van Gerwen;11-3;Dave Chisnall
2017;Michael van Gerwen;11-2;Jonny Clayton
2018;Daryl Gurney;11-9;Michael van Gerwen
2019;Michael van Gerwen;11-9;Gerwyn Price
2020;Michael van Gerwen;11-10;Mervyn King
2021;Peter Wright;11-10;Ryan Searle
2022;Michael van Gerwen;11-6;Rob Cross
2023;Luke Humphries;11-9;Michael van Gerwen
2024;Luke Humphries;11-7;Luke Littler
2025;Luke Littler;11-8;Nathan Aspinall""")
add("European Championship","""2008;Phil Taylor;11-5;Adrian Lewis
2009;Phil Taylor;11-3;Steve Beaton
2010;Phil Taylor;11-1;Wayne Jones
2011;Phil Taylor;11-8;Adrian Lewis
2012;Simon Whitlock;11-5;Wes Newton
2013;Adrian Lewis;11-6;Simon Whitlock
2014;Michael van Gerwen;11-4;Terry Jenkins
2015;Michael van Gerwen;11-10;Gary Anderson
2016;Michael van Gerwen;11-1;Mensur Suljović
2017;Michael van Gerwen;11-7;Rob Cross
2018;James Wade;11-8;Simon Whitlock
2019;Rob Cross;11-6;Gerwyn Price
2020;Peter Wright;11-4;James Wade
2021;Rob Cross;11-8;Michael van Gerwen
2022;Ross Smith;11-8;Michael Smith
2023;Peter Wright;11-6;James Wade
2024;Ritchie Edhouse;11-3;Jermaine Wattimena
2025;Gian van Veen;11-10;Luke Humphries""")
add("World Series Finals","""2015;Michael van Gerwen;11-10;Peter Wright
2016;Michael van Gerwen;11-9;Peter Wright
2017;Michael van Gerwen;11-6;Gary Anderson
2018;James Wade;11-10;Michael Smith
2019;Michael van Gerwen;11-2;Danny Noppert
2020;Gerwyn Price;11-9;Rob Cross
2021;Jonny Clayton;11-6;Dimitri Van den Bergh
2022;Gerwyn Price;11-10;Dirk van Duijvenbode
2023;Michael van Gerwen;11-4;Nathan Aspinall
2024;Luke Littler;11-4;Michael Smith
2025;Michael van Gerwen;11-7;Luke Littler""")
add("World Cup (Teams)","""2010;Niederlande (Raymond van Barneveld, Co Stompé);4–2;Wales (Mark Webster, Barrie Bates)
2012;England (Phil Taylor, Adrian Lewis);4–3;Australien (Simon Whitlock, Paul Nicholson)
2013;England (Phil Taylor, Adrian Lewis);3–1;Belgien (Kim Huybrechts, Ronny Huybrechts)
2014;Niederlande (Michael van Gerwen, Raymond van Barneveld);3–0;England (Phil Taylor, Adrian Lewis)
2015;England (Phil Taylor, Adrian Lewis);3–2;Schottland (Gary Anderson, Peter Wright)
2016;England (Phil Taylor, Adrian Lewis);3–2;Niederlande (Michael van Gerwen, Raymond van Barneveld)
2017;Niederlande (Michael van Gerwen, Raymond van Barneveld);3–1;Wales (Mark Webster, Gerwyn Price)
2018;Niederlande (Michael van Gerwen, Raymond van Barneveld);3–1;Schottland (Gary Anderson, Peter Wright)
2019;Schottland (Gary Anderson, Peter Wright);3–1;Irland (Steve Lennon, William O'Connor)
2020;Wales (Gerwyn Price, Jonny Clayton);3–0;England (Michael Smith, Rob Cross)
2021;Schottland (Peter Wright, John Henderson);3–1;Österreich (Mensur Suljović, Rowby-John Rodriguez)
2022;Australien (Damon Heta, Simon Whitlock);3–1;Wales (Gerwyn Price, Jonny Clayton)
2023;Wales (Gerwyn Price, Jonny Clayton);10–2;Schottland (Peter Wright, Gary Anderson)
2024;England (Luke Humphries, Michael Smith);10–6;Österreich (Mensur Suljović, Rowby-John Rodriguez)
2025;Nordirland (Josh Rock, Daryl Gurney);10–9;Wales (Gerwyn Price, Jonny Clayton)""")
out=[{"y":y,"tu":T[y]} for y in sorted(T,reverse=True)]
json.dump(out,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),sum(len(x['tu']) for x in out))
