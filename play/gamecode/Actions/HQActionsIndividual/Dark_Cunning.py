async def dark_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_is_unit() and \
                primary_player.headquarters[unit_pos].get_card_type() != "Warlord":
            primary_player.ready_given_pos(planet_pos, unit_pos)
            self.action_object.action_chosen = ""
            self.mode = "Normal"
            self.action_object.player_with_action = ""
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a non-warlord unit.")
