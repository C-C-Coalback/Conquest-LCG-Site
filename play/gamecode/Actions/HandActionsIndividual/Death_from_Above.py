async def death_from_above(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if card.get_is_unit():
        if card.get_mobile() and not card.check_for_a_trait("Elite"):
            last_planet = self.determine_last_planet()
            primary_player.add_card_to_planet(card, last_planet)
            primary_player.remove_card_from_hand(int(game_update_string[2]))
            if int(game_update_string[2]) < primary_player.aiming_reticle_coords_hand:
                primary_player.aiming_reticle_coords_hand -= 1
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not Mobile and non-Elite.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
