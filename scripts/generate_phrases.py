#!/usr/bin/env python3
"""Generate ~1000 medium-difficulty Spanish phrases with English glosses."""
from __future__ import annotations

import json
from pathlib import Path

# Hand-crafted medium phrases (not tourist 101)
SEED = [
    ("No me di cuenta de que la reunión era hoy.", "I didn't realize the meeting was today."),
    ("¿Me podrías echar una mano con esto cuando tengas un momento?", "Could you give me a hand with this when you have a moment?"),
    ("Todavía no he decidido si voy a ir o no.", "I still haven't decided whether I'm going to go or not."),
    ("Me parece bien, siempre y cuando terminemos a tiempo.", "That works for me, as long as we finish on time."),
    ("No hace falta que vengas si estás muy ocupado.", "You don't need to come if you're very busy."),
    ("¿Te importaría bajar un poco la música?", "Would you mind turning the music down a bit?"),
    ("Llevo semanas intentando resolver este problema.", "I've been trying to solve this problem for weeks."),
    ("Si hubiera sabido, te habría avisado antes.", "If I had known, I would have told you sooner."),
    ("No es que no quiera; es que no puedo ahora mismo.", "It's not that I don't want to; it's that I can't right now."),
    ("¿Qué te parece si lo dejamos para la semana que viene?", "How about we leave it for next week?"),
    ("Me cuesta creer que haya pasado tanto tiempo.", "I find it hard to believe so much time has passed."),
    ("Por más que lo intento, no me sale bien.", "No matter how hard I try, I can't get it right."),
    ("No te preocupes, yo me encargo del resto.", "Don't worry, I'll take care of the rest."),
    ("¿Sería posible reprogramar la cita para el jueves?", "Would it be possible to reschedule the appointment for Thursday?"),
    ("Acabo de enterarme de la noticia y no sé qué pensar.", "I just found out about the news and I don't know what to think."),
    ("En cuanto llegue a casa, te llamo.", "As soon as I get home, I'll call you."),
    ("No tiene sentido discutir si no vamos a cambiar de opinión.", "There's no point arguing if we're not going to change our minds."),
    ("Me alegra mucho que hayas podido venir.", "I'm really glad you were able to come."),
    ("¿Me podrías explicar cómo funciona esto otra vez?", "Could you explain how this works again?"),
    ("Aunque llueva, vamos a salir igual.", "Even if it rains, we're still going out."),
    ("No estoy seguro de haber entendido bien la pregunta.", "I'm not sure I understood the question correctly."),
    ("Deberíamos haber salido más temprano para evitar el tráfico.", "We should have left earlier to avoid traffic."),
    ("¿Te has enterado de lo que pasó ayer en la oficina?", "Did you hear about what happened at the office yesterday?"),
    ("Me da igual lo que digan los demás.", "I don't care what other people say."),
    ("No me siento cómodo hablando de eso en público.", "I don't feel comfortable talking about that in public."),
    ("Si no te importa, prefiero quedarme en casa esta noche.", "If you don't mind, I'd rather stay home tonight."),
    ("Llevo un rato esperando y todavía no ha llegado nadie.", "I've been waiting a while and no one has shown up yet."),
    ("¿Podrías repetir lo que acabas de decir un poco más despacio?", "Could you repeat what you just said a bit more slowly?"),
    ("No me había dado cuenta de lo importante que era para ti.", "I hadn't realized how important it was to you."),
    ("Vamos a tener que posponer el viaje por el mal tiempo.", "We're going to have to postpone the trip because of the bad weather."),
    ("Me resulta difícil concentrarme cuando hay tanto ruido.", "I find it hard to concentrate when there's so much noise."),
    ("¿Crees que valdría la pena intentarlo de nuevo?", "Do you think it would be worth trying again?"),
    ("No hace tanto frío como yo pensaba.", "It's not as cold as I thought."),
    ("Apenas he dormido esta noche por la preocupación.", "I barely slept last night because of worry."),
    ("Si me lo hubieras dicho, te habría ayudado sin problema.", "If you had told me, I would have helped you without a problem."),
    ("No veo la hora de que lleguen las vacaciones.", "I can't wait for the vacation to get here."),
    ("¿Me dejas un segundo? Tengo que contestar este mensaje.", "Give me a second? I have to answer this message."),
    ("Estoy hasta las narices de escuchar la misma excusa.", "I'm fed up with hearing the same excuse."),
    ("No te tomes a mal lo que te voy a decir.", "Don't take what I'm about to say the wrong way."),
    ("Más vale prevenir que lamentar, ¿no crees?", "Better safe than sorry, don't you think?"),
    ("Me da la impresión de que algo no cuadra.", "I get the feeling that something doesn't add up."),
    ("¿Cuánto tiempo te lleva llegar al trabajo cada día?", "How long does it take you to get to work each day?"),
    ("No me apetece nada salir con este tiempo.", "I don't feel like going out at all in this weather."),
    ("Todavía me cuesta conjugiar algunos verbos irregulares.", "I still struggle to conjugate some irregular verbs."),
    ("Si sigues así, vas a terminar agotado.", "If you keep this up, you're going to end up exhausted."),
    ("¿Me podrías recomendar un buen restaurante por aquí cerca?", "Could you recommend a good restaurant around here?"),
    ("No sabía que fueras tan bueno cocinando.", "I didn't know you were so good at cooking."),
    ("Vamos a dejarlo por hoy y mañana lo retomamos.", "Let's leave it for today and pick it up again tomorrow."),
    ("Me sorprende que no te hayas enterado todavía.", "I'm surprised you haven't heard yet."),
    ("No me digas que se te olvidó otra vez.", "Don't tell me you forgot again."),
]

# Medium-pattern builders (natural, not fill-in-the-blank tourist lines)
SUBJECTS = [
    ("No me di cuenta de que", "I didn't realize that"),
    ("Me parece que", "It seems to me that"),
    ("No creo que", "I don't think that"),
    ("Es posible que", "It's possible that"),
    ("Me alegra que", "I'm glad that"),
    ("Me molesta que", "It bothers me that"),
    ("Me sorprende que", "I'm surprised that"),
    ("No me gusta que", "I don't like that"),
    ("Ojalá que", "I hope that"),
    ("Es importante que", "It's important that"),
    ("No tiene sentido que", "It doesn't make sense that"),
    ("Me da igual que", "I don't care that"),
    ("Prefiero que", "I prefer that"),
    ("Te recomiendo que", "I recommend that you"),
    ("Te aconsejo que", "I advise you to"),
    ("No hace falta que", "There's no need for you to"),
    ("Es mejor que", "It's better that"),
    ("Me temo que", "I'm afraid that"),
    ("Resulta que", "It turns out that"),
    ("Supongo que", "I suppose that"),
]

CLAUSES = [
    ("tengas tiempo esta semana.", "you have time this week."),
    ("lleguemos antes de las seis.", "we arrive before six."),
    ("hayan cancelado el vuelo.", "they canceled the flight."),
    ("no podamos terminar hoy.", "we can't finish today."),
    ("te sientas mejor mañana.", "you feel better tomorrow."),
    ("haya un error en la factura.", "there's a mistake on the bill."),
    ("debas hablar con tu jefe.", "you should talk to your boss."),
    ("nos veamos el fin de semana.", "we see each other on the weekend."),
    ("no te guste la idea.", "you don't like the idea."),
    ("haya tráfico a esa hora.", "there's traffic at that time."),
    ("puedas acompañarme.", "you can come with me."),
    ("se haya olvidado de la cita.", "they forgot about the appointment."),
    ("tengamos que posponerlo.", "we have to postpone it."),
    ("no sea tan complicado.", "it's not that complicated."),
    ("venga más gente de la esperada.", "more people come than expected."),
    ("no te hayas enterado todavía.", "you haven't heard yet."),
    ("debas descansar un poco.", "you should rest a bit."),
    ("funcione sin problemas.", "it works without problems."),
    ("no me hayas entendido mal.", "you haven't misunderstood me."),
    ("valga la pena el esfuerzo.", "the effort is worth it."),
]

QUESTIONS = [
    ("¿Me podrías decir cómo se llega a la estación?", "Could you tell me how to get to the station?"),
    ("¿Cuánto tiempo te va a llevar terminar el informe?", "How long is it going to take you to finish the report?"),
    ("¿Te importaría cerrar la ventana, por favor?", "Would you mind closing the window, please?"),
    ("¿Has pensado ya en lo que te propuse ayer?", "Have you thought yet about what I suggested yesterday?"),
    ("¿Qué harías tú en mi lugar?", "What would you do in my place?"),
    ("¿Me dejas revisar el documento un momento?", "Can I look over the document for a moment?"),
    ("¿Crees que llegaremos a tiempo si salimos ahora?", "Do you think we'll make it on time if we leave now?"),
    ("¿Por qué no me lo dijiste antes?", "Why didn't you tell me earlier?"),
    ("¿Te parece bien si cambiamos de tema?", "Is it okay with you if we change the subject?"),
    ("¿Cuándo fue la última vez que hablaste con ellos?", "When was the last time you spoke with them?"),
    ("¿Me podrías prestar el cargador un rato?", "Could you lend me the charger for a bit?"),
    ("¿Estás seguro de que ese es el camino correcto?", "Are you sure that's the right way?"),
    ("¿Qué te parece si comemos fuera esta noche?", "How about we eat out tonight?"),
    ("¿No te parece un poco caro para lo que es?", "Don't you think it's a bit expensive for what it is?"),
    ("¿Me ayudas a bajar estas cajas, por favor?", "Will you help me bring these boxes down, please?"),
    ("¿Has visto las llaves del coche por alguna parte?", "Have you seen the car keys anywhere?"),
    ("¿Quieres que te recoja en la estación?", "Do you want me to pick you up at the station?"),
    ("¿Te acuerdas de dónde dejamos el archivo?", "Do you remember where we left the file?"),
    ("¿Podemos hablar de esto en privado?", "Can we talk about this in private?"),
    ("¿Cuánto te costó arreglar la pantalla?", "How much did it cost you to fix the screen?"),
]

TIME_PHRASES = [
    ("En cuanto termine de trabajar, salgo contigo.", "As soon as I finish work, I'll go out with you."),
    ("Llevo meses sin ver a mis primos.", "I haven't seen my cousins in months."),
    ("Hace años que no venía a este barrio.", "It's been years since I came to this neighborhood."),
    ("Dentro de un rato te mando el enlace.", "In a little while I'll send you the link."),
    ("Desde que me mudé, casi no salgo.", "Since I moved, I hardly go out."),
    ("A lo largo de la semana iré resolviendo los detalles.", "Over the course of the week I'll work out the details."),
    ("De vez en cuando me gusta cocinar algo especial.", "Every now and then I like to cook something special."),
    ("Al final del día estoy demasiado cansado para salir.", "At the end of the day I'm too tired to go out."),
    ("Antes de que te vayas, ¿puedes firmar esto?", "Before you leave, can you sign this?"),
    ("Después de pensarlo mucho, decidí aceptar la oferta.", "After thinking it over a lot, I decided to accept the offer."),
    ("Mientras esperamos, ¿quieres un café?", "While we wait, do you want a coffee?"),
    ("Hasta que no lo vea con mis propios ojos, no lo creo.", "Until I see it with my own eyes, I won't believe it."),
    ("Cada vez que intento llamar, está ocupado.", "Every time I try to call, it's busy."),
    ("La próxima vez avísame con más antelación.", "Next time let me know further in advance."),
    ("Todavía no he tenido tiempo de leer el correo.", "I still haven't had time to read the email."),
]

OPINION = [
    ("En mi opinión, deberíamos esperar un poco más.", "In my opinion, we should wait a little longer."),
    ("A mi modo de ver, no es tan grave como parece.", "The way I see it, it's not as serious as it seems."),
    ("Personalmente, prefiero no meterme en eso.", "Personally, I'd rather not get involved in that."),
    ("No estoy de acuerdo con la forma en que se manejó.", "I don't agree with the way it was handled."),
    ("Tienes razón en parte, pero no del todo.", "You're partly right, but not entirely."),
    ("Me da la sensación de que no nos están contando todo.", "I get the feeling they're not telling us everything."),
    ("Desde mi punto de vista, vale la pena el riesgo.", "From my point of view, the risk is worth it."),
    ("No me convence del todo esa explicación.", "That explanation doesn't fully convince me."),
    ("Sinceramente, esperaba algo mejor.", "Honestly, I expected something better."),
    ("Con el tiempo te darás cuenta de que tenías razón.", "In time you'll realize you were right."),
]

WORK = [
    ("Tengo que entregar el informe antes del mediodía.", "I have to turn in the report before noon."),
    ("¿Podemos retrasar la reunión media hora?", "Can we push the meeting back half an hour?"),
    ("No pude conectarme a la videollamada por un fallo técnico.", "I couldn't join the video call because of a technical glitch."),
    ("Voy a tener que trabajar hasta tarde esta noche.", "I'm going to have to work late tonight."),
    ("¿Me pasas la versión actualizada del archivo?", "Can you send me the updated version of the file?"),
    ("Estamos cortos de personal esta semana.", "We're short-staffed this week."),
    ("Necesito que me confirmes la asistencia de todos.", "I need you to confirm everyone's attendance."),
    ("El cliente pidió un cambio de última hora.", "The client asked for a last-minute change."),
    ("No me da tiempo a revisar todo antes de la presentación.", "I don't have time to review everything before the presentation."),
    ("¿Quién se va a encargar de preparar la agenda?", "Who's going to take care of preparing the agenda?"),
    ("Acabamos de cerrar un trato bastante importante.", "We just closed a fairly important deal."),
    ("Me pidieron que cubriera el turno de alguien.", "They asked me to cover someone else's shift."),
    ("Todavía estoy esperando una respuesta del proveedor.", "I'm still waiting for a reply from the supplier."),
    ("Vamos a tener que recortar el presupuesto un poco.", "We're going to have to cut the budget a bit."),
    ("¿Te parece bien si te incluyo en la cadena de correos?", "Is it okay if I include you on the email thread?"),
]

SOCIAL = [
    ("¿Te apetece que organicemos algo para el sábado?", "Do you feel like organizing something for Saturday?"),
    ("No pude ir a la fiesta porque me sentía mal.", "I couldn't go to the party because I felt sick."),
    ("Hacía mucho que no nos veíamos.", "It had been a long time since we saw each other."),
    ("¿Me presentas a tus amigos?", "Will you introduce me to your friends?"),
    ("Me lo pasé muy bien anoche, gracias por invitarme.", "I had a great time last night, thanks for inviting me."),
    ("Si quieres, te dejo en casa al volver.", "If you want, I can drop you off at home on the way back."),
    ("No hace falta que traigas nada, ya está todo listo.", "You don't need to bring anything, everything is already ready."),
    ("¿Conoces a alguien que pueda recomendarme un dentista?", "Do you know anyone who can recommend a dentist?"),
    ("Vamos a quedar a las ocho delante del cine.", "We're going to meet at eight in front of the movie theater."),
    ("Me dio mucha pena no poder acompañarte.", "I was really sorry I couldn't go with you."),
]

TRAVEL = [
    ("Perdí la conexión y tuve que esperar tres horas.", "I missed the connection and had to wait three hours."),
    ("¿Dónde se puede comprar un billete de tren por aquí?", "Where can you buy a train ticket around here?"),
    ("Me robaron la cartera en el metro, por desgracia.", "Unfortunately, my wallet was stolen on the subway."),
    ("¿Cuánto se tarda en llegar al centro en autobús?", "How long does it take to get downtown by bus?"),
    ("Reservé una habitación con desayuno incluido.", "I booked a room with breakfast included."),
    ("No encuentro mi pasaporte y el vuelo sale en dos horas.", "I can't find my passport and the flight leaves in two hours."),
    ("¿Me podrías indicar dónde está la parada de taxis?", "Could you show me where the taxi stand is?"),
    ("El hotel estaba más lejos del centro de lo que pensaba.", "The hotel was farther from downtown than I thought."),
    ("¿Aceptan tarjeta o solo efectivo?", "Do they take cards or cash only?"),
    ("Tuve que hacer escala en Madrid antes de llegar aquí.", "I had to connect in Madrid before getting here."),
]

CONDITIONAL = [
    ("Si tuviera más tiempo, aprendería otro idioma.", "If I had more time, I'd learn another language."),
    ("Te lo prestaria si no lo necesitara yo también.", "I'd lend it to you if I didn't need it myself too."),
    ("Si me lo hubieras pedido, te habría ayudado.", "If you had asked me, I would have helped you."),
    ("¿Qué harías si te tocara la lotería?", "What would you do if you won the lottery?"),
    ("Si no fuera por el tráfico, ya estaríamos allí.", "If it weren't for the traffic, we'd already be there."),
    ("Me gustaría ir, pero no creo que pueda.", "I'd like to go, but I don't think I can."),
    ("Si siguieras practicando, mejorarías rápido.", "If you kept practicing, you'd improve quickly."),
    ("No saldría con este frío ni aunque me pagaran.", "I wouldn't go out in this cold even if they paid me."),
    ("Si estuvieras en mi lugar, ¿qué harías?", "If you were in my place, what would you do?"),
    ("Te llamaría más a menudo si no estuviera tan ocupado.", "I'd call you more often if I weren't so busy."),
]

IDIOMS_MEDIUM = [
    ("No te hagas el loco: sabes perfectamente de qué hablo.", "Don't play dumb: you know exactly what I'm talking about."),
    ("Eso me suena a chino; no entiendo nada.", "That's all Greek to me; I don't understand a thing."),
    ("Al final costó un ojo de la cara.", "In the end it cost an arm and a leg."),
    ("No hay mal que por bien no venga.", "Every cloud has a silver lining."),
    ("Más vale tarde que nunca, ¿no?", "Better late than never, right?"),
    ("Está lloviendo a cántaros; mejor nos quedamos.", "It's raining cats and dogs; we'd better stay."),
    ("No te rayes: todo se va a solucionar.", "Don't stress out: everything will work out."),
    ("Me estás tomando el pelo, ¿verdad?", "You're pulling my leg, right?"),
    ("Eso es pan comido para alguien con tu experiencia.", "That's a piece of cake for someone with your experience."),
    ("No le des más vueltas: ya tomaste la decisión.", "Stop overthinking it: you've already made the decision."),
    ("Me dejaste con la miel en los labios con esa historia.", "You left me hanging with that story."),
    ("Estamos en las mismas: nadie sabe qué hacer.", "We're in the same boat: nobody knows what to do."),
]

EXTRA_PAIRS = [
    ("No me había fijado en ese detalle.", "I hadn't noticed that detail."),
    ("¿Me echas un vistazo a este párrafo?", "Can you take a look at this paragraph for me?"),
    ("Voy a tener que irme ya si no quiero perder el tren.", "I'm going to have to leave now if I don't want to miss the train."),
    ("Me resulta más fácil explicarlo con un ejemplo.", "I find it easier to explain it with an example."),
    ("No te lo tomes a pecho: no era una crítica personal.", "Don't take it to heart: it wasn't a personal criticism."),
    ("¿Te parece si lo hablamos con calma mañana?", "How about we talk it over calmly tomorrow?"),
    ("Acabo de darme cuenta de que dejé el móvil en casa.", "I just realized I left my phone at home."),
    ("No me esperaba una respuesta tan rápida.", "I wasn't expecting such a quick reply."),
    ("¿Podrías hablar un poco más alto? Casi no te oigo.", "Could you speak a little louder? I can barely hear you."),
    ("Me da vergüenza admitirlo, pero no lo sabía.", "I'm embarrassed to admit it, but I didn't know."),
    ("Si te sirve de consuelo, a mí me pasó lo mismo.", "If it's any comfort, the same thing happened to me."),
    ("No hace falta que te disculpes; no pasa nada.", "You don't need to apologize; it's fine."),
    ("Estoy entre la espada y la pared con esta decisión.", "I'm between a rock and a hard place with this decision."),
    ("¿Me puedes recordar que compre pan al volver?", "Can you remind me to buy bread on the way back?"),
    ("No me convence del todo, pero lo intentaré.", "I'm not totally convinced, but I'll try."),
    ("Llevo todo el día dándole vueltas al asunto.", "I've been turning the matter over in my head all day."),
    ("¿Te importaría si abro un poco la ventana?", "Would you mind if I open the window a bit?"),
    ("Me quedé sin palabras cuando me lo contaron.", "I was speechless when they told me."),
    ("No es para tanto; se puede arreglar.", "It's not that big a deal; it can be fixed."),
    ("¿Cuánto te falta para terminar?", "How much do you have left to finish?"),
]


def build() -> list[dict]:
    seen: set[str] = set()
    out: list[dict] = []

    def add(es: str, en: str, tags: list[str]) -> None:
        es = es.strip()
        en = en.strip()
        if not es or es in seen:
            return
        seen.add(es)
        out.append(
            {
                "id": f"p{len(out):04d}",
                "es": es,
                "en": en,
                "level": "medium",
                "tags": tags,
            }
        )

    for es, en in SEED:
        add(es, en, ["seed"])
    for es, en in QUESTIONS:
        add(es, en, ["question"])
    for es, en in TIME_PHRASES:
        add(es, en, ["time"])
    for es, en in OPINION:
        add(es, en, ["opinion"])
    for es, en in WORK:
        add(es, en, ["work"])
    for es, en in SOCIAL:
        add(es, en, ["social"])
    for es, en in TRAVEL:
        add(es, en, ["travel"])
    for es, en in CONDITIONAL:
        add(es, en, ["conditional"])
    for es, en in IDIOMS_MEDIUM:
        add(es, en, ["idiom"])
    for es, en in EXTRA_PAIRS:
        add(es, en, ["extra"])

    for s_es, s_en in SUBJECTS:
        for c_es, c_en in CLAUSES:
            add(f"{s_es} {c_es}", f"{s_en} {c_en}", ["subjunctive", "pattern"])

    # Additional medium templates
    starters = [
        ("La verdad es que", "The truth is that"),
        ("Lo que pasa es que", "The thing is that"),
        ("A fin de cuentas", "At the end of the day"),
        ("Por lo que entiendo", "From what I understand"),
        ("Según lo que me dijeron", "According to what they told me"),
        ("Por si acaso", "Just in case"),
        ("En cuanto a eso", "As for that"),
        ("Hablando de otra cosa", "Speaking of something else"),
        ("Sin ir más lejos", "Without going any further"),
        ("Dicho sea de paso", "By the way"),
    ]
    endings = [
        ("no estoy del todo convencido.", "I'm not entirely convinced."),
        ("vamos a tener que esperar un poco.", "we're going to have to wait a bit."),
        ("no es tan sencillo como parece.", "it's not as simple as it seems."),
        ("habría que hablarlo con más calma.", "we ought to talk it over more calmly."),
        ("no me había parado a pensarlo.", "I hadn't stopped to think about it."),
        ("prefiero no precipitarme.", "I'd rather not rush into it."),
        ("aún no tengo una respuesta clara.", "I still don't have a clear answer."),
        ("habrá que ver cómo evoluciona.", "we'll have to see how it develops."),
        ("no quiero meterme donde no me llaman.", "I don't want to stick my nose where it doesn't belong."),
        ("conviene tener un plan B.", "it's wise to have a plan B."),
        ("no me hace mucha gracia la idea.", "I'm not too keen on the idea."),
        ("habría que confirmarlo por escrito.", "we should confirm it in writing."),
        ("no conviene dejarlo para el final.", "it's not a good idea to leave it to the last minute."),
        ("me parece una buena oportunidad.", "it seems like a good opportunity to me."),
        ("no está de más pedirlo por favor.", "it doesn't hurt to ask politely."),
    ]
    for a_es, a_en in starters:
        for b_es, b_en in endings:
            add(f"{a_es} {b_es}", f"{a_en} {b_en}", ["discourse"])

    # Situational medium lines
    situations = [
        ("Perdona que te interrumpa, pero necesito un momento.", "Sorry to interrupt, but I need a moment."),
        ("No es por criticar, pero creo que hay una forma mejor.", "Not to criticize, but I think there's a better way."),
        ("Si no es mucha molestia, ¿me podrías ayudar con esto?", "If it's not too much trouble, could you help me with this?"),
        ("Disculpa el retraso; el tráfico estaba imposible.", "Sorry for the delay; the traffic was impossible."),
        ("Te agradezco mucho que te hayas tomado el tiempo.", "I really appreciate you taking the time."),
        ("No sabía cómo decírtelo sin que te sintieras mal.", "I didn't know how to tell you without making you feel bad."),
        ("Me gustaría pedirte un favor, si no es abuso.", "I'd like to ask you a favor, if it's not too much."),
        ("¿Podemos retomar la conversación más tarde?", "Can we pick up the conversation later?"),
        ("No quiero aburrirte con los detalles, pero es importante.", "I don't want to bore you with the details, but it's important."),
        ("Si te soy sincero, no esperaba esa reacción.", "If I'm honest with you, I wasn't expecting that reaction."),
        ("Me equivoqué y asumo la responsabilidad.", "I made a mistake and I take responsibility."),
        ("No hace falta que te justifiques tanto.", "You don't need to justify yourself so much."),
        ("¿Me dejas terminar la frase, por favor?", "Let me finish the sentence, please?"),
        ("Creo que nos estamos desviando del tema principal.", "I think we're getting off the main topic."),
        ("Para que nos entendamos: no es un no definitivo.", "Just so we're clear: it's not a definitive no."),
        ("No me malinterpretes; solo estoy pidiendo claridad.", "Don't get me wrong; I'm only asking for clarity."),
        ("Si te parece, lo dejamos por escrito para evitar confusiones.", "If you agree, we'll put it in writing to avoid confusion."),
        ("Me parece razonable lo que propones.", "What you're proposing seems reasonable to me."),
        ("No estoy en condiciones de decidirlo ahora mismo.", "I'm not in a position to decide it right now."),
        ("Cuando puedas, échale un vistazo y me dices.", "When you can, take a look and let me know."),
        ("No quiero sonar insistente, pero necesito una respuesta.", "I don't want to sound pushy, but I need an answer."),
        ("¿Hay alguna forma de acelerar el proceso?", "Is there any way to speed up the process?"),
        ("Me da la impresión de que no estamos en la misma página.", "I get the impression we're not on the same page."),
        ("Vamos a ser realistas: no da tiempo a hacerlo todo.", "Let's be realistic: there isn't time to do everything."),
        ("Si surge algún imprevisto, avísame enseguida.", "If something unexpected comes up, let me know right away."),
        ("No me gusta dejar las cosas a medias.", "I don't like leaving things half-done."),
        ("¿Te parece que estamos exagerando un poco?", "Do you think we're overreacting a bit?"),
        ("Prefiero pecar de prudente que arrepentirme después.", "I'd rather be too careful than regret it later."),
        ("No es que dude de ti; es que el plazo es muy justo.", "It's not that I doubt you; it's that the deadline is very tight."),
        ("En cuanto sepa algo más, te lo comunico.", "As soon as I know anything more, I'll let you know."),
        ("Me parece una idea interesante, aunque arriesgada.", "It seems like an interesting idea, though risky."),
        ("No quiero quitarte tiempo si estás a tope.", "I don't want to take up your time if you're swamped."),
        ("¿Podemos dividirnos el trabajo para ir más rápido?", "Can we split the work to go faster?"),
        ("Al final salió mejor de lo que esperábamos.", "In the end it turned out better than we expected."),
        ("No me había planteado esa posibilidad.", "I hadn't considered that possibility."),
        ("Si te parece bien, yo me encargo de la parte técnica.", "If it's okay with you, I'll handle the technical part."),
        ("No quiero que se malinterprete mi silencio.", "I don't want my silence to be misinterpreted."),
        ("¿Me puedes resumir lo más importante en dos minutos?", "Can you sum up the most important points in two minutes?"),
        ("Estoy de acuerdo en lo general, pero no en los detalles.", "I agree in general, but not on the details."),
        ("No me siento preparado para asumir eso todavía.", "I don't feel ready to take that on yet."),
        ("¿Hay algo que pueda hacer para facilitar las cosas?", "Is there anything I can do to make things easier?"),
        ("Me costó mucho admitir que necesitaba ayuda.", "It was hard for me to admit I needed help."),
        ("No es el momento más adecuado para discutir esto.", "It's not the best time to discuss this."),
        ("Si cambias de opinión, aquí estoy.", "If you change your mind, I'm here."),
        ("No quiero presionarte, pero el tiempo apremia.", "I don't want to pressure you, but time is short."),
        ("¿Te parece justo lo que están pidiendo?", "Do you think what they're asking is fair?"),
        ("Me parece que nos estamos complicando la vida.", "I think we're overcomplicating things for ourselves."),
        ("No me gusta dejar a nadie fuera de la conversación.", "I don't like leaving anyone out of the conversation."),
        ("Cuando termines, ¿me mandas una copia?", "When you finish, will you send me a copy?"),
        ("No había caído en que era feriado.", "It hadn't occurred to me that it was a holiday."),
    ]
    for es, en in situations:
        add(es, en, ["situational"])

    # Pad toward 1000 with more natural combinations
    more_a = [
        ("No me esperaba", "I wasn't expecting"),
        ("Me resulta raro que", "I find it strange that"),
        ("No entiendo por qué", "I don't understand why"),
        ("Me pregunto si", "I wonder if"),
        ("No estoy seguro de si", "I'm not sure whether"),
        ("Me da miedo que", "I'm afraid that"),
        ("Me da rabia que", "It makes me angry that"),
        ("Me da pena que", "It makes me sad that"),
        ("Me da igual si", "I don't care if"),
        ("Me parece injusto que", "It seems unfair to me that"),
    ]
    more_b = [
        ("esto se resolviera tan rápido.", "this would be resolved so quickly."),
        ("no te hayan avisado con tiempo.", "they didn't give you advance notice."),
        ("tengamos que empezar de cero.", "we have to start from scratch."),
        ("no haya otra alternativa.", "there isn't another alternative."),
        ("se retrase otra vez el envío.", "the shipment is delayed again."),
        ("no puedas venir al final.", "you can't come in the end."),
        ("haya malentendidos entre nosotros.", "there are misunderstandings between us."),
        ("no nos den una explicación clara.", "they don't give us a clear explanation."),
        ("deba cancelar mis planes.", "I have to cancel my plans."),
        ("no salga como esperábamos.", "it doesn't turn out as we expected."),
        ("me haya equivocado de dirección.", "I got the address wrong."),
        ("no te guste lo que te voy a proponer.", "you don't like what I'm going to propose."),
        ("haya que esperar hasta el lunes.", "we have to wait until Monday."),
        ("no se den cuenta del esfuerzo.", "they don't notice the effort."),
        ("tengamos menos opciones de las que pensaba.", "we have fewer options than I thought."),
    ]
    for a_es, a_en in more_a:
        for b_es, b_en in more_b:
            add(f"{a_es} {b_es}", f"{a_en} {b_en}", ["emotion", "pattern"])

    # Final filler from remaining natural lines if under 1000
    fillers = [
        ("No me digas más: ya me imagino el final.", "Don't tell me more: I can already imagine the ending."),
        ("¿Me dejas pensarlo un par de días?", "Can you let me think it over for a couple of days?"),
        ("No es oro todo lo que reluce, ya lo sabes.", "All that glitters is not gold, as you know."),
        ("Me pillaste en mal momento, ¿puedo devolverte la llamada?", "You caught me at a bad time; can I call you back?"),
        ("Si te soy franco, no lo veo tan claro.", "If I'm frank with you, I don't see it that clearly."),
        ("No quiero que te hagas ilusiones en vano.", "I don't want you to get your hopes up for nothing."),
        ("¿Me confirmas cuando lo tengas listo?", "Will you confirm when you have it ready?"),
        ("Me parece una exageración, con todo respeto.", "It seems like an exaggeration, with all due respect."),
        ("No me hagas caso si estoy siendo pesado.", "Don't mind me if I'm being annoying."),
        ("Cuando menos te lo esperas, aparecen las soluciones.", "When you least expect it, solutions show up."),
    ]
    # Expand fillers with days/places lightly
    days = [
        ("el lunes", "on Monday"),
        ("el martes", "on Tuesday"),
        ("el miércoles", "on Wednesday"),
        ("el jueves", "on Thursday"),
        ("el viernes", "on Friday"),
        ("el sábado", "on Saturday"),
        ("el domingo", "on Sunday"),
        ("la semana que viene", "next week"),
        ("este fin de semana", "this weekend"),
        ("a mediados de mes", "in the middle of the month"),
    ]
    day_templates = [
        ("¿Te viene bien quedar {d} por la tarde?", "Does meeting {d} in the afternoon work for you?"),
        ("Tengo que entregar todo {d} sin falta.", "I have to turn everything in {d} without fail."),
        ("Si no llueve, salimos {d} por la mañana.", "If it doesn't rain, we're going out {d} in the morning."),
        ("¿Puedes revisar el borrador {d} a más tardar?", "Can you review the draft by {d} at the latest?"),
        ("No creo que esté listo antes de {d}.", "I don't think it'll be ready before {d}."),
    ]
    for d_es, d_en in days:
        for t_es, t_en in day_templates:
            add(t_es.format(d=d_es), t_en.format(d=d_en), ["scheduling"])

    for es, en in fillers:
        add(es, en, ["filler"])

    # Cap / ensure at least near 1000
    return out[:1000] if len(out) >= 1000 else out


def main() -> None:
    phrases = build()
    dest = Path(__file__).resolve().parents[1] / "src" / "data" / "phrases.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(phrases, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {len(phrases)} phrases -> {dest}")


if __name__ == "__main__":
    main()
