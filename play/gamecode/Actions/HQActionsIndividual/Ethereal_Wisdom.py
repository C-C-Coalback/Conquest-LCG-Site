async def ethereal_wisdom(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_is_unit():
            if primary_player.check_if_faction_given_pos(-2, unit_pos, "Tau", own_event=True):
                primary_player.headquarters[unit_pos].extra_traits_eop += "Ethereal"
                primary_player.headquarters[unit_pos].extra_attack_until_end_of_phase += 1
                primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                primary_player.aiming_reticle_coords_hand = None
                primary_player.resolve_played_any_event()
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not a Tau unit.")
