async def beasthunter_wyches(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if primary_player.get_ability_given_pos(-2, unit_pos) == "Beasthunter Wyches":
        if primary_player.headquarters[unit_pos].get_reaction_available():
            if primary_player.spend_resources(1):
                primary_player.headquarters[unit_pos].set_reaction_available(False)
                primary_player.summon_token_at_hq("Khymera", 1)
                self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "That unit has already used its reaction.")
