async def ferocious_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_card_type() == "Synapse" or \
                primary_player.headquarters[unit_pos].get_card_type() == "Warlord":
            primary_player.headquarters[unit_pos].brutal_eocr = True
            card_name = primary_player.headquarters[unit_pos].get_name()
            await self.send_update_message("Made " + card_name + " Brutal for one combat round.")
            self.action_cleanup()
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
