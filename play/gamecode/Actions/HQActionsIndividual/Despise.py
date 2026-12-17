async def despise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].check_for_a_trait("Ally", primary_player.etekh_trait):
            if primary_player.sacrifice_card_in_hq(unit_pos):
                self.action_object.player_with_action = secondary_player.name_player
                primary_player.sacced_card_for_despise = True
                if primary_player.sacced_card_for_despise and secondary_player.sacced_card_for_despise:
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                    await secondary_player.dark_eldar_event_played()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an Ally unit.")
