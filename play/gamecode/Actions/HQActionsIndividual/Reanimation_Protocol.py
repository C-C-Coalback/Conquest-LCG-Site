async def reanimation_protocol(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.check_if_faction_given_pos(-2, unit_pos, "Necrons", own_event=True) and \
                primary_player.headquarters[unit_pos].get_is_unit():
            primary_player.remove_damage_from_pos(-2, unit_pos, 2, healing=True)
            if not primary_player.harbinger_of_eternity_active:
                primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Card is not a Necrons unit.")
