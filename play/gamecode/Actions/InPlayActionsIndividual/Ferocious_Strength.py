async def ferocious_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        planet_pos = int(game_update_string[2])
        unit_pos = int(game_update_string[3])
        if primary_player.get_card_given_pos(planet_pos, unit_pos).get_card_type() == "Synapse" or \
                primary_player.get_card_given_pos(planet_pos, unit_pos).get_card_type() == "Warlord":
            primary_player.get_card_given_pos(planet_pos, unit_pos).brutal_eocr = True
            card_name = primary_player.get_card_given_pos(planet_pos, unit_pos).get_name()
            await self.send_update_message("Made " + card_name + " Brutal for one combat round.")
            primary_player.resolve_played_any_event()
            self.action_cleanup()
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a warlord or synapse unit.")
