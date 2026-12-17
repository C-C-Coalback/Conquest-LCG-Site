async def twisted_wracks(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = self.preloaded_find_card(primary_player.cards[hand_pos])
    if card.check_for_a_trait("Torture"):
        primary_player.discard_card_from_hand(hand_pos)
        planet_pos, unit_pos = self.action_object.position_of_actioned_card
        primary_player.ready_given_pos(planet_pos, unit_pos)
        primary_player.reset_aiming_reticle_in_play(planet_pos, unit_pos)
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is does not have Torture trait.")
