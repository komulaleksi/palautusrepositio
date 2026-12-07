from enum import Enum
from tkinter import ttk, constants, StringVar


class SuoritettavaKomento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self, _operandi):
        raise NotImplementedError


class SummaKomento(SuoritettavaKomento):
    def suorita(self, operandi):
        self._sovelluslogiikka.plus(operandi)


class ErotusKomento(SuoritettavaKomento):
    def suorita(self, operandi):
        self._sovelluslogiikka.miinus(operandi)


class NollausKomento(SuoritettavaKomento):
    def suorita(self, _operandi):
        self._sovelluslogiikka.nollaa()


class KumoaKomento(SuoritettavaKomento):
    def suorita(self, _operandi):
        pass


class Komento(Enum):
    SUMMA = SummaKomento
    EROTUS = ErotusKomento
    NOLLAUS = NollausKomento
    KUMOA = KumoaKomento


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root

    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=lambda: self._suorita_komento(Komento.SUMMA)
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=lambda: self._suorita_komento(Komento.EROTUS)
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Komento.NOLLAUS)
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Komento.KUMOA)
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def _suorita_komento(self, komento):
        try:
            arvo = int(self._syote_kentta.get())
        except ValueError:
            arvo = 0

        komento.value(self._sovelluslogiikka).suorita(arvo)

        self._kumoa_painike["state"] = constants.NORMAL

        if self._sovelluslogiikka.arvo() == 0:
            self._nollaus_painike["state"] = constants.DISABLED
        else:
            self._nollaus_painike["state"] = constants.NORMAL

        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())
