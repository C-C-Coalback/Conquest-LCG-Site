async def khymera_den(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        planet_pos = int(game_update_string[2])
        unit_pos = int(game_update_string[3])
        if primary_player.get_card_given_pos(planet_pos, unit_pos).get_name() == "Khymera":
            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            self.action_object.misc_counter += 1
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Khymera.")
