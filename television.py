class Television:

    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """Creates a tv with default settings."""
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL
        self.__prev_volume = Television.MIN_VOLUME

    def power(self) -> None:
        """Turns the tv on or off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mutes or unmutes the tv."""
        if self.__status:
            if not self.__muted:
                self.__prev_volume = self.__volume
                self.__volume = Television.MIN_VOLUME
                self.__muted = True
            else:
                self.__volume = self.__prev_volume
                self.__muted = False

    def channel_up(self) -> None:
        """Increases the channel."""
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """Decreases the channel."""
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """Increases the volume."""
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
            self.__prev_volume = self.__volume

    def volume_down(self) -> None:
        """Decreases the volume."""
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
            self.__prev_volume = self.__volume

    def __str__(self) -> str:
        """Returns the tv details."""
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"