async def kauyon_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_card_given_pos(planet_pos, unit_pos).check_for_a_trait(
                "Ethereal", primary_player.etekh_trait):
            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
            self.action_object.chosen_first_card = True
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an Ethereal unit.")
